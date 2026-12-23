# Copyright 2026 Akretion (https://www.akretion.com).
# Copyright 2026 Raphaël Reverdy <raphael.reverdy@akretion.com>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Shopinvader Search Engine Ecotax",
    "summary": "Export the ecotax amounts by country and sector",
    "version": "18.0.1.0.0",
    "development_status": "Alpha",
    "category": "e-commerce",
    "website": "https://github.com/shopinvader/odoo-shopinvader-search-engine",
    "author": "Akretion",
    "license": "AGPL-3",
    "depends": [
        "account_ecotax",
        "sale_channel_search_engine",
        "shopinvader_search_engine",
    ],
    "data": [
        "views/sale_channel_views.xml",
    ],
    "installable": True,
}
