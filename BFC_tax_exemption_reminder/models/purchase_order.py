# Part of Odoo. See LICENSE file for full copyright and licensing details.

from datetime import date

from odoo import _, api, models


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    @api.onchange("partner_id")
    def _onchange_partner_id_exemption_warning(self):
        partner = self.partner_id
        if not partner or not partner.exemption_required:
            return None
        if not partner.exemption_avaliable or (
            partner.expiry_date_of_exemption and partner.expiry_date_of_exemption < date.today()
        ):
            return {
                "warning": {
                    "title": _("Warning"),
                    "message": _(
                        "Dieser Lieferant verfügt über keine gültige Freistellungsbescheinigung. Bitte überprüfen Sie dies, bevor Sie fortfahren."
                    ),
                }
            }
