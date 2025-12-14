from odoo import models, fields, api


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    vendor_kpi = fields.Float(string="Total KPI (%)", readonly=True, compute='_compute_vendor_kpi')

    @api.depends('product_id', 'product_qty', 'product_uom', 'partner_id', 'company_id')
    def _compute_vendor_kpi(self):
        for line in self:
            if not line.product_id or not line.order_id.partner_id:
                line.vendor_kpi = 0.0
                continue

            seller = line.product_id._select_seller(
                partner_id=line.order_id.partner_id,
                quantity=line.product_qty,
                date=line.order_id.date_order or fields.Date.today(),
                uom_id=line.product_uom,
                params=line._get_select_sellers_params()
            )
            if seller:
                line.vendor_kpi = seller.total_kpis or 0.0
            else:
                line.vendor_kpi = 0.0