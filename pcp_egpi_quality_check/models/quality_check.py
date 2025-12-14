from odoo import models,fields,api
from odoo.exceptions import ValidationError


class QualityCheck(models.Model):
    _inherit = 'quality.check'

    pro_qty = fields.Float(string='Checked Quantity')
    stock_move_line_id = fields.Many2one('stock.move.line',compute='_get_move_line')


    @api.constrains('pro_qty')
    def _check_pro_qty(self):
        for rec in self:
            if rec.pro_qty < 0 :
                raise ValidationError("please entre that Checked quantity it can not be less than Zero !")
            if rec.stock_move_line_id and rec.pro_qty > rec.stock_move_line_id.quantity:
                raise ValidationError("Checked quantity can not be greater than received quantity!")

    @api.depends('product_id','picking_id')
    def _get_move_line(self):
        for rec in self:
            if rec.product_id and rec.picking_id :
                move_line = rec.picking_id.move_line_ids.filtered(lambda ml: ml.product_id == rec.product_id)
                rec.stock_move_line_id = move_line[:1]
            else:
                rec.stock_move_line_id = False

    def do_pass(self):
        res = super(QualityCheck, self).do_pass()
        for rec in self:
            if rec.stock_move_line_id:
                self._check_pro_qty()
                if rec.pro_qty > 0 :
                    scrap_quantity = self.env['stock.scrap'].sudo().create({
                        'product_id': rec.product_id.id,
                        'scrap_qty': rec.pro_qty,
                        'origin': rec.picking_id.name,
                    })
                    scrap_reason = self.env['stock.scrap.reason.tag'].sudo().search([('name','=','sample_test')],limit=1)
                    if not scrap_reason:
                        scrap_reason = self.env['stock.scrap.reason.tag'].sudo().create({
                            'name': 'sample_test',
                        })
                    scrap_quantity.write({
                        'scrap_reason_tag_ids': [(6,0,[scrap_reason.id])]
                    })
                    scrap_quantity.action_validate()
        return res