# Copyright 2026 Akretion (https://www.akretion.com).
# Copyright 2026 Raphaël Reverdy <raphael.reverdy@akretion.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests.common import TransactionCase, tagged
from odoo.tools import float_round


@tagged("post_install", "-at_install")
class TestShopinvaderEcotax(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        fr = cls.env.ref("base.fr")
        be = cls.env.ref("base.be")
        Sector = cls.env["ecotax.sector"]
        Classif = cls.env["account.ecotax.classification"]
        deee = Sector.create({"name": "DEEE", "mandatory_display": True})
        corepile = Sector.create({"name": "Corepile"})
        asl = Sector.create({"name": "ASL"})
        recupel = Sector.create({"name": "Recupel"})

        def classif(name, sector, amount, country):
            return Classif.create(
                {
                    "name": name,
                    "ecotax_type": "fixed",
                    "default_fixed_ecotax": amount,
                    "product_status": "M",
                    "supplier_status": "MAN",
                    "sector_id": sector.id,
                    "country_ids": [(6, 0, country.ids)],
                }
            )

        cls.product = cls.env["product.product"].create(
            {
                "name": "e-Bike",
                "ecotax_line_product_ids": [
                    (0, 0, {"classification_id": classif(n, s, a, c).id})
                    for n, s, a, c in (
                        ("DEEE", deee, 0.20, fr),
                        ("Pile", corepile, 1.20, fr),
                        ("ASL", asl, 3.14, fr),
                        ("Recupel", recupel, 0.3306, be),
                    )
                ],
            }
        )

    def test_none(self):
        self.assertListEqual(
            self.product._get_shopinvader_ecotax(False),
            [
                {
                    "country": "fr",
                    "amount": 0.2,
                    "sector": "DEEE",
                    "mandatory_display": True,
                },
            ],
        )

    def test_detail(self):
        self.assertListEqual(
            self.product._get_shopinvader_ecotax("detail"),
            [
                {
                    "country": "be",
                    "amount": 0.3306,
                    "sector": "Recupel",
                    "mandatory_display": False,
                },
                {
                    "country": "fr",
                    "amount": 0.2,
                    "sector": "DEEE",
                    "mandatory_display": True,
                },
                {
                    "country": "fr",
                    "amount": 1.2,
                    "sector": "Corepile",
                    "mandatory_display": False,
                },
                {
                    "country": "fr",
                    "amount": 3.14,
                    "sector": "ASL",
                    "mandatory_display": False,
                },
            ],
        )

    def test_sum(self):
        digits = self.env["decimal.precision"].precision_get("Ecotax")
        self.assertListEqual(
            self.product._get_shopinvader_ecotax("sum"),
            [
                {
                    "country": "be",
                    "amount": 0.3306,
                    "sector": "Other eco-contributions",
                    "mandatory_display": False,
                },
                {
                    "country": "fr",
                    "amount": 0.2,
                    "sector": "DEEE",
                    "mandatory_display": True,
                },
                {
                    "country": "fr",
                    "amount": float_round(1.2 + 3.14, precision_digits=digits),
                    "sector": "Other eco-contributions",
                    "mandatory_display": False,
                },
            ],
        )
