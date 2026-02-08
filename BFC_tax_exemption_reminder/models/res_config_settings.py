# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    exemption_lead_days = fields.Integer(
        string="Exemption reminder lead days", config_parameter="exemption_reminder.lead_days", default=42
    )
    exemption_responsible_user_ids = fields.Many2many(
        "res.users",
        "exemption_responsible_rel",
        related="company_id.exemption_responsible_user_ids",
        readonly=False,
    )
