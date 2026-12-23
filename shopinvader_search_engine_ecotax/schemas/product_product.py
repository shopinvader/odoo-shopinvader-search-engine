# Copyright 2026 Akretion (https://www.akretion.com).
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from extendable_pydantic import StrictExtendableBaseModel

from odoo.addons.shopinvader_product.schemas import ProductProduct as BaseProduct


class ProductEcotax(StrictExtendableBaseModel):
    country: str = ""
    amount: float = 0
    sector: str = ""
    mandatory_display: bool = False


class ProductProduct(BaseProduct, extends=True):
    ecotaxes: list[ProductEcotax] = []

    @classmethod
    def from_product_product(cls, odoo_rec):
        obj = super().from_product_product(odoo_rec)
        obj.ecotaxes = [
            ProductEcotax(**vals) for vals in odoo_rec.shopinvader_ecotax or []
        ]
        return obj
