from odoo import models,fields,api
from odoo.exceptions import ValidationError


class VendorKpis(models.Model):
    _name = 'vendor.kpis'
    _description = 'Vendor Kpis'

    name = fields.Char(required=True)


class KpisLine(models.Model):
    _name = 'kpis.line'
    _description = 'Kpis Line'

    Kpi_id = fields.Many2one('vendor.kpis', required=True)
    progress = fields.Integer(help="Progress from zero knowledge (0%) to fully mastered (100%).")
    supplierinfo_id = fields.Many2one('product.supplierinfo')

    @api.constrains('progress')
    def _check_progress(self):
        for rec in self:
            if not  (0 <= rec.progress <= 100) :
                raise ValidationError("Progress should be a number between 0 and 100.")