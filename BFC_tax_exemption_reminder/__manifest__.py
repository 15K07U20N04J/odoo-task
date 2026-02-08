# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    #  Information
    "name": "Business First Consulting GmbH - Tax Exemption Certificates",
    "version": "19.0.1.0.0",
    "category": "Customization",
    "summary": "Tax Exemption Certificate Reminder",
    "description": """
Business First Consulting GmbH  |  TaskID: 5402718
==========================================================================
Implement a scheduled reminder that automatically creates an activity on the supplier contact when the tax exemption certificate is approaching expiry.
Display a warning pop-up during Purchase Order creation if the supplier does not have a valid tax exemption certificate.
    """,
    # Author
    "author": "Odoo PS",
    "website": "https://www.odoo.com",
    "license": "LGPL-3",
    # Dependency
    "depends": ["base", "purchase", "mail", "contacts"],
    "data": [
        "views/res_partner_views.xml",
        "views/res_config_settings_views.xml",
        "data/cron.xml",
    ],
    # Other
    "installable": True,
}
