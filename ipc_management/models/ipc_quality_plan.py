# -*- coding: utf-8 -*-
from odoo import models, fields

class IpcQualityPlanLine(models.Model):
    _name = 'ipc.quality.plan.line'
    _description = 'IPC Quality Plan Line'

    operation_id = fields.Many2one('mrp.routing.workcenter', string='Operation', required=True)
    test_type_id = fields.Many2one('ipc.test.type', string='Test', required=True)

    frequency_type = fields.Selection([
        ('all', 'Every Batch'),
        ('nth', 'Every Nth Batch'),
        # ('random', 'Random Sampling (%)'), # يمكن إضافتها مستقبلاً
    ], string="Frequency Type", default='all', required=True)
    
    frequency_value = fields.Integer(string="Frequency Value", default=1, help="e.g., check every 5 batches.")

    is_mandatory = fields.Boolean(string="Is Mandatory?", related='test_type_id.is_mandatory', readonly=True)