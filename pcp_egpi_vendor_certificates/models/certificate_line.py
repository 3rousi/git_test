from odoo import models, fields


class CertificateLine(models.Model):
    _name = 'certificate.line'
    _description = 'Certificate Line'

    partner_id = fields.Many2one('res.partner')
    certificate_id = fields.Many2one('vendor.certificate',required=True)
    issuer = fields.Char(related='certificate_id.issuer')
    issue_date = fields.Date()
    expiration_date = fields.Date(required=True)
    certificate_pdf = fields.Binary()
    certificate_pdf_name = fields.Char()