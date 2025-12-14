from odoo import fields, models

class Products(models.Model):
    _inherit = "product.template"

    arabic_name = fields.Char()
    old_code = fields.Char()
    length = fields.Float()
    width = fields.Float()
    height = fields.Float()
    density = fields.Float()