from odoo import models, fields, api


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    approved = fields.Boolean()
    to_approve = fields.Boolean(compute="_check_to_approve_pickings", store=True)
    has_approve_group = fields.Boolean(compute="_check_has_group")
    is_storage_operation = fields.Boolean(compute="_check_storage_operation")

    def button_action_approve(self):
        for rec in self:
            rec.approved = True
            rec.to_approve = False

    def _check_has_group(self):
        for rec in self:
            if self.env.user.has_group('pcp_egpi_stock_control_approval.group_control_approval'):
                rec.has_approve_group = True
            else:
                rec.has_approve_group = False

    @api.depends('picking_type_id')
    def _check_storage_operation(self):
        for rec in self:
            if rec.picking_type_id == rec.picking_type_id.warehouse_id.store_type_id:
                rec.is_storage_operation = True
            else:
                rec.is_storage_operation = False

    @api.depends('is_storage_operation','state', 'quality_check_todo')
    def _check_to_approve_pickings(self):
        for rec in self:
            rec.to_approve = rec.is_storage_operation and rec.state == 'assigned' and not rec.quality_check_todo
