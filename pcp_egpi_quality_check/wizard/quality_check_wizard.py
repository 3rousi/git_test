from odoo import models, fields, api


class QualityCheckWizard(models.TransientModel):
    _inherit = 'quality.check.wizard'


    pro_qty = fields.Float(string='Checked Quantity',related='current_check_id.pro_qty', readonly=False)
    picking_id = fields.Many2one('stock.picking',related='current_check_id.picking_id')