# Part of Odoo. See LICENSE file for full copyright and licensing details.

from datetime import date, timedelta

from odoo import _, api, fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    exemption_required = fields.Boolean(string="Exemption Required")
    exemption_avaliable = fields.Boolean(string="Exemption Available")
    issue_date_of_exemption = fields.Date(string="Date of Exemption")
    expiry_date_of_exemption = fields.Date(string="Expiry of exemption")
    is_activity_created = fields.Boolean(string="Is Activity Created")

    @api.onchange('expiry_date_of_exemption')
    def _onchange_partner_id_exemption_warning(self):
        for partner in self:
            partner.is_activity_created = False

    def cron_exemption_expiry_reminder(self):
        param = self.env["ir.config_parameter"].sudo()
        lead_days = int(param.get_param("exemption_reminder.lead_days"))
        responsible_user_ids = self.env.company.exemption_responsible_user_ids.ids
        partners = self.search([
            ("expiry_date_of_exemption", "<=", date.today() + timedelta(days=lead_days)),
            ("exemption_required", "=", True),
            ("exemption_avaliable", "=", True),
            ('is_activity_created', '=', False),
        ])
        activity_vals = []
        for partner in partners:
            for user_id in responsible_user_ids:
                activity_vals.append({
                    "activity_type_id": self.env.ref("mail.mail_activity_data_todo").id,
                    "user_id": user_id,
                    "res_model_id": self.env["ir.model"]._get_id("res.partner"),
                    "res_id": partner.id,
                    "date_deadline": partner.expiry_date_of_exemption,
                    "summary": _("Exemption Certificate Expiry Reminder"),
                    "note": _("The tax exemption certificate for supplier %s will expire on %s.")
                    % (partner.name, partner.expiry_date_of_exemption),
                })
        if activity_vals:
            self.env['mail.activity'].create(activity_vals)
            partners.write({'is_activity_created': True})
