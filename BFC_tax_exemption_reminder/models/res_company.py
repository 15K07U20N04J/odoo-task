# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    exemption_responsible_user_ids = fields.Many2many(
        "res.users",
        "exemption_responsible_rel",
        string="Exemption responsible user",
    )
