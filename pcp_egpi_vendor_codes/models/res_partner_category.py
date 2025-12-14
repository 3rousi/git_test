from odoo import models, fields

class ResPartnerCategory(models.Model):
    _inherit = 'res.partner.category'

    code = fields.Char()

    def write(self, vals):
        res = super().write(vals)
        if 'code' in vals:
            for tag in self:
                all_categs = tag | tag._get_all_descendants()
                vendor_partners = all_categs.mapped('partner_ids').filtered(lambda p: p.supplier_rank > 0)
                for partner in vendor_partners:
                    tag_code = partner.compute_partner_tags_code(partner.category_id)
                    partner.ref = f"{tag_code}{partner.id}"
        return res

    def _get_all_descendants(self):
        all_descendants = self.child_ids
        for child in self.child_ids:
            all_descendants |= child._get_all_descendants()
        return all_descendants
