# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _

class RepairOrder(models.Model):
    _inherit = 'repair.order'

    def _compute_task_count(self):
        for rec in self:
            rec.task_count = len(rec.task_ids)

    task_ids = fields.Many2many('project.task', string="Tasks")
    task_count = fields.Integer('Task Count', compute='_compute_task_count')

    def open_create_task_wizard(self):
        return {
            'view_type': 'form',
            'view_mode': 'form',
            'res_model': 'create.task.wizard',
            'type': 'ir.actions.act_window',
            'target': 'new',
            'res_id': False,
            'context': self.env.context,
        }
    
    def action_view_tasks(self):
        tree_view = self.env.ref('project.view_task_tree2', False)
        form_view = self.env.ref('project.view_task_form2', False)
        kanban_view = self.env.ref('project.view_task_kanban', False)
        for tasks in self.task_ids:
            domain = [('repair_id','=', tasks.repair_id.id),('is_repair','=', True)]
        return {
            'name': 'Task',
            'type': 'ir.actions.act_window',
            'view_type': 'form',
            'view_mode': 'tree,form',
            'res_model': 'project.task',
            'views': [( kanban_view.id, 'kanban' ),( tree_view.id, 'tree' ), ( form_view.id, 'form' )],
            'view_id': kanban_view.id,
            'domain': domain,
            'context': {'create':0,'edit': 0},
        }