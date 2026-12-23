# Copyright 2026 Akretion (https://www.akretion.com).
# Copyright 2026 Raphaël Reverdy <raphael.reverdy@akretion.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models


class SaleChannel(models.Model):
    _inherit = "sale.channel"

    ecotax_other_display = fields.Selection(
        selection=[
            ("detail", "Detail by sector"),
            ("sum", "Sum as other eco-contributions"),
        ],
        string="Other Ecotaxes Display",
        help="How to display the ecotaxes whose sector is not a mandatory "
        "display one (mandatory display sectors, like DEEE, are always shown).\n"
        "Empty: not displayed.",
    )
