from odoo import models, fields


class VendorCertificate(models.Model):
    _name = 'vendor.certificate'
    _description = 'Vendor Certificate'

    name = fields.Char(required=True)
    issuer = fields.Char(required=True)



