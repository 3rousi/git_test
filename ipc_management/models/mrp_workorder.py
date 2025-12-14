# -*- coding: utf-8 -*-
from odoo import models
from odoo.exceptions import UserError
from odoo.tools.translate import _

class MrpWorkorder(models.Model):
    _inherit = 'mrp.workorder'

    def button_start(self):
        res = super(MrpWorkorder, self).button_start()
        for workorder in self:
            existing_checks = self.env['ipc.check'].search_count([('workorder_id', '=', workorder.id)])
            if existing_checks > 0:
                continue
            
            planned_tests = workorder.operation_id.ipc_test_type_ids
            if planned_tests:
                for test in planned_tests:
                    self.env['ipc.check'].create({
                        'workorder_id': workorder.id,
                        'ipc_test_type_id': test.id,
                        'state': 'in_progress',
                    })
        return res

    def button_finish(self):
        failed_mandatory_checks = self.env['ipc.check'].search_count([
            ('workorder_id', 'in', self.ids),
            ('state', '=', 'fail'),
            ('ipc_test_type_id.is_mandatory', '=', True)
        ])

        if failed_mandatory_checks > 0:
            raise UserError(_("You cannot finish this work order because one or more mandatory quality checks have failed."))
        
        return super(MrpWorkorder, self).button_finish()