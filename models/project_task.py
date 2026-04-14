# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _

class ProjectTask(models.Model):
    _inherit = 'project.task'

    repair_id = fields.Many2one('repair.order', string="Repair Order")
    is_repair = fields.Boolean(string="Repair")