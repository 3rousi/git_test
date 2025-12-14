# -*- coding: utf-8 -*-
from odoo import models, fields

class MrpRoutingWorkcenter(models.Model):
    _inherit = 'mrp.routing.workcenter'

    ipc_test_type_ids = fields.Many2many(
        'ipc.test.type',
        relation='mrp_routing_workcenter_ipc_test_type_rel',
        column1='routing_workcenter_id',
        column2='test_type_id',
        string='IPC Tests'
    )