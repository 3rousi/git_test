from odoo import models, fields, api
from odoo.exceptions import ValidationError


class ResPartner(models.Model):
    _inherit = 'res.partner'


    apis = fields.Boolean(string='APIs',default=False,help='Active Pharmaceutical Ingredients')
    certificate_ids = fields.One2many('certificate.line','partner_id')

    @api.constrains('apis', 'certificate_ids')
    def _check_certificate_required_if_apis(self):
        for rec in self:
            if rec.apis and not rec.certificate_ids:
                raise ValidationError("You must add at least one Certificate if 'APIs' is checked.")