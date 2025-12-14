# -*- coding: utf-8 -*-
from odoo import models, fields

class IpcCheck(models.Model):
    _name = 'ipc.check'
    _description = 'In-Process Control Check'

    name = fields.Char(string='Check', related='ipc_test_type_id.parameter', readonly=True)
    workorder_id = fields.Many2one('mrp.workorder', string='Work Order', required=True, ondelete='cascade')
    product_id = fields.Many2one(related='workorder_id.product_id', string='Product', readonly=True)
    ipc_test_type_id = fields.Many2one('ipc.test.type', string='Test Type', required=True)
    state = fields.Selection([
        ('todo', 'To Do'),
        ('in_progress', 'In Progress'),
        ('pass', 'Pass'),
        ('fail', 'Fail'),
    ], string='Status', default='todo', readonly=True, copy=False)
    result_numeric = fields.Float(string='Numeric Result')
    result_passfail = fields.Selection([('pass', 'Pass'), ('fail', 'Fail')], string='Pass/Fail Result')
    result_text = fields.Char(string='Text Result')
    expected_result_type = fields.Selection(related='ipc_test_type_id.result_type', readonly=True)
    min_value = fields.Float(related='ipc_test_type_id.min_value', readonly=True)
    max_value = fields.Float(related='ipc_test_type_id.max_value', readonly=True)

    def action_pass(self):
        self.write({'state': 'pass'})

    def action_fail(self):
        self.write({'state': 'fail'})
        for check in self:
            self.env['quality.alert'].create({
                'product_id': check.product_id.id,
                'workorder_id': check.workorder_id.id,
                'title': f"IPC Failure: {check.name}",
                'description': f"The test '{check.name}' failed for product '{check.product_id.name}'.\n"
                               f"Work Order: {check.workorder_id.name}",
            })