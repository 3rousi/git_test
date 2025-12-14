from odoo import models, fields, api


class ApprovalProductLine(models.Model):
    _inherit = 'approval.product.line'


    price = fields.Float(related='seller_id.price',readonly=False)