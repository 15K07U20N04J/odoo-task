# Part of Odoo. See LICENSE file for full copyright and licensing details.

import re

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class ProjectProject(models.Model):
    _inherit = 'project.project'

    project_number = fields.Char(
        string="Project Number",
        copy=False,
        help="Must start with 'B-' followed by numbers only (e.g. B-1814)",
        size=6,
    )

    @api.constrains('project_number')
    def _check_project_number_format(self):
        if self.project_number and not re.fullmatch(r'B-\d{4}', self.project_number):
            raise ValidationError(
                    "Project Number must start with 'B-' followed by four digit only (e.g. B-1814)."
                )

    @api.depends("name", "project_number")
    @api.depends_context("use_project_number")
    def _compute_display_name(self):
        super()._compute_display_name()
        use_project_number = self.env.context.get("use_project_number")
        for rec in self:
            rec.display_name = rec.project_number if use_project_number else rec.name or ""
