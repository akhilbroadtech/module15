# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

from odoo import api, fields, models, _

class TaskWizard(models.Model):
    _name = 'create.task.wizard'
    _description = 'Create Task Wizard'

    project_id = fields.Many2one('project.project', string="Project")
    name = fields.Char(string="Title")
    user_ids = fields.Many2many('res.users', string="Assignees")
    allocated_hours = fields.Float(string="Allocated Hours")
    date_deadline = fields.Datetime(string="Deadline")
    tag_ids = fields.Many2many('project.tags', string="Tags")
    description = fields.Html(string="Description", sanitize_attributes=False)
    
    def create_task_button(self):
        active_id = self.env.context.get('active_id')
        project_task = self.env['project.task']
        repair_order = self.env['repair.order'].browse(active_id)
        for rec in self:
            vals = {
                'name': rec.name,
                'project_id': rec.project_id.id,
                'user_ids': [(6, 0, rec.user_ids.ids)],
                'planned_hours': rec.allocated_hours,
                'date_deadline': rec.date_deadline,
                'tag_ids': [(6, 0, rec.tag_ids.ids)],
                'description': rec.description,
                'is_repair': True,
                'repair_id': repair_order.id,
            }
            task = project_task.create(vals)
            repair_order.update({
                'task_ids':[(4, task.id)]
            })