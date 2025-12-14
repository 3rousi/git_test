# -*- coding: utf-8 -*-
from odoo import models, fields

class IpcTestType(models.Model):
    _name = 'ipc.test.type'
    _description = 'IPC Test Type'
    _rec_name = 'parameter'

    category_id = fields.Many2one(
        'ipc.test.category',
        string='Inspection Type',
        required=True
    )
    parameter = fields.Char(string='Sub-Type/Parameter', required=True)
    result_type = fields.Selection([
        ('pass_fail', 'Pass/Fail'),
        ('numeric', 'Numeric Value'),
        ('range', 'Numeric Range'),
        ('text', 'Text'),
    ], string='Expected Result Type', default='pass_fail', required=True)
    min_value = fields.Float(string='Min Value')
    max_value = fields.Float(string='Max Value')
    linked_stage_id = fields.Many2one(
        'mrp.routing.workcenter',
        string='Linked Stage'
    )
    notes = fields.Text(string='Instructions')
    is_mandatory = fields.Boolean(
        string="Is Mandatory?", 
        default=True, 
        help="If checked, a failure in this test will block the work order from being completed."
    )