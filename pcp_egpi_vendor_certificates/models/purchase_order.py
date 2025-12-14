from datetime import timedelta
from odoo.exceptions import ValidationError
from odoo import models, fields, api


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    partner_certificate_warning = fields.Text(compute='_compute_partner_certificate_warning')

    @api.depends('partner_id')
    def _compute_partner_certificate_warning(self):
        today = fields.Date.today()
        for rec in self:
            rec.partner_certificate_warning = ''
            if rec.partner_id.apis and rec.partner_id.certificate_ids:
                expires_certs = []
                for certs in rec.partner_id.certificate_ids:
                    if certs.expiration_date and today <= certs.expiration_date <= today + timedelta(days=30):
                        expires_certs.append(f"- {certs.certificate_id.name} ({certs.expiration_date})")
                if expires_certs:
                    rec.partner_certificate_warning = (f"{rec.partner_id.name} has certificates expiring soon:\n" +
                                                       "\n".join(expires_certs))


    def _check_partner_certificates(self, partner_id):
        if not partner_id:
            return
        partner = self.env['res.partner'].browse(partner_id)
        for cert in partner.certificate_ids:
            if cert.expiration_date and cert.expiration_date <= fields.date.today():
                raise ValidationError(
                    f"You cannot create or confirm a Purchase Order for {partner.name}.\n"
                    f"Certificate {cert.certificate_id.name} is expiring on {cert.expiration_date}."
                )

    def button_confirm(self):
        for order in self:
            self._check_partner_certificates(order.partner_id.id)
        return super().button_confirm()


    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            self._check_partner_certificates(vals.get('partner_id'))
        return super().create(vals_list)
