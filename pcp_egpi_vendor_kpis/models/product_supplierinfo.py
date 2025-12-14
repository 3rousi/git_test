from odoo import models, fields, api


class ProductSupplierInfo(models.Model):
    _inherit = 'product.supplierinfo'

    kpis_line_ids = fields.One2many('kpis.line','supplierinfo_id')
    total_kpis = fields.Float(compute='_get_total_kpis',store=True)

    @api.depends('kpis_line_ids')
    def _get_total_kpis(self):
        for rec in self:
            if rec.kpis_line_ids:
                rec.total_kpis = sum(rec.kpis_line_ids.mapped('progress')) / len(rec.kpis_line_ids)
            else:
                rec.total_kpis = 0.0