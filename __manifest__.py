# -*- coding: utf-8 -*-
# Part of BrowseInfo. See LICENSE file for full copyright and licensing details.

{
    "name" : "Create Task from Repair Order | Convert Repair Order into Task | Quick Create Task from Rapair",
    "version" : "15.0.0.0",
    "category" : "Project",
    'summary': 'Convert repair request into task creation from repair order to task allocation from repair order to project task from repair order link repair order with task count on repair order from task create multiple task from repair convert repair request into task',
    "description": """Create Task from Repair Order Odoo App streamlines repair management by seamlessly converting repair orders into tasks, ensuring better tracking and efficient workflow management. This app enables businesses to quickly generate tasks directly from repair orders, linking them to relevant projects for better coordination and accountability. It enhances that all necessary details are automatically transferred to the task, users can also add details like project, assignees, allocated hours, deadline and descriptions. By integrating repair orders with task management, businesses can efficiently monitor progress, allocate resources, and improve communication between teams.""",
    "author": "BROWSEINFO",
    "price": 0,
    "currency": 'EUR',
    'website': 'https://www.browseinfo.com/demo-request?app=bi_task_from_repair&version=15&edition=Community',
    "depends" : ['base','repair','project'],
    "data": [
        'security/ir.model.access.csv',
        'wizard/create_task_wizard_view.xml',
        'views/view_repair_order.xml',
    ],
    'license': 'OPL-1',
    "auto_install": False,
    "installable": True,
    "live_test_url":'https://www.browseinfo.com/demo-request?app=bi_task_from_repair&version=15&edition=Community',
    "images":["static/description/Banner.gif"],
}
