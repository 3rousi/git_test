from odoo import models, fields, api


class ResPartner(models.Model):
    _inherit = 'res.partner'


    def compute_partner_tags_code(self, tags):
        def get_full_code(tag):
            codes = []
            while tag:
                if tag.code:
                    codes.insert(0, tag.code)
                tag = tag.parent_id
            return ''.join(codes)

        return ''.join(get_full_code(tag) for tag in tags if tag.code)

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        vendor_records = records.filtered(lambda p: p.supplier_rank > 0)
        for record in vendor_records:
            if record.category_id:
                tag_code = self.compute_partner_tags_code(record.category_id)
                record.ref = f"{tag_code}{record.id}"
            else:
                record.ref = False
        return records

    def write(self, vals):
        res = super().write(vals)
        if 'category_id' in vals:
            vendor_records = self.filtered(lambda p: p.supplier_rank > 0)
            for record in vendor_records:
                if record.category_id:
                    tag_code = self.compute_partner_tags_code(record.category_id)
                    record.ref = f"{tag_code}{record.id}"
                else:
                    record.ref = False
        return res
