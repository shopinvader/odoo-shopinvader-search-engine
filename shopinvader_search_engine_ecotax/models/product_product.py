# Copyright 2026 Akretion (https://www.akretion.com).
# Copyright 2026 Raphaël Reverdy <raphael.reverdy@akretion.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from collections import defaultdict

from odoo import api, fields, models


class ProductProduct(models.Model):
    _inherit = "product.product"

    shopinvader_ecotax = fields.Json(compute="_compute_shopinvader_ecotax")

    @api.depends_context("channel_id", "lang")
    def _compute_shopinvader_ecotax(self):
        # channel_id is set by sale_channel_search_engine on serialization
        channel = self.env["sale.channel"].browse(self.env.context.get("channel_id"))
        mode = channel.exists().ecotax_other_display
        for record in self:
            record.shopinvader_ecotax = record._get_shopinvader_ecotax(mode)

    def _get_shopinvader_ecotax(self, mode=False):
        """List of {country, amount, sector} dicts.

        Lines of mandatory display sectors (e.g. DEEE) are always exported
        one entry per sector.
        The other ecotax depend on `mode`:
        - False: not exported
        - detail: one entry per sector
        - sum: one entry "Other eco-contributions" by country
        `country` is the ISO code, or "" if the country is not def
        """
        self.ensure_one()
        other_label = self.env._("Other eco-contributions")
        amounts = defaultdict(float)
        # (country, sector, mandatory) -> amount
        for line in self.all_ecotax_line_product_ids:
            sector = line.classification_id.sector_id
            mandatory = sector.mandatory_display
            if not mandatory and not mode:
                continue
            if mandatory or mode == "detail":
                sector_name = sector.name or ""
            else:
                sector_name = other_label
            countries = line.country_ids.mapped("code") or [""]
            for country in countries:
                amounts[(country.lower(), sector_name, mandatory)] += line.amount
        return [
            {
                "country": country,
                "amount": amount,
                "sector": sector_name,
                "mandatory_display": mandatory,
            }
            for (country, sector_name, mandatory), amount in sorted(
                amounts.items(), key=lambda item: (item[0][0], not item[0][2])
            )
            if amount
        ]
