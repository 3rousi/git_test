from odoo import models, fields, api


class ApprovalRequest(models.Model):
    _inherit = 'approval.request'

    amount = fields.Float(string="Amount", compute='_get_request_amount', store=True)

    @api.depends('product_line_ids')
    def _get_request_amount(self):
        for rec in self:
            if rec.product_line_ids:
                rec.amount = sum(rec.product_line_ids.mapped('price'))
            else:
                rec.amount = 0.0
            rec._update_approvers_required()

    @api.onchange('approver_ids')
    def _onchange_approvers(self):
        self._update_approvers_required()

    def _update_approvers_required(self):
        for rec in self:
            if rec.amount <= 0:
                continue
            rec.approver_ids.write({'required': False})
            lower_approvers = []
            higher_approvers = []
            for approver in rec.approver_ids:
                limits = self.env['approval.limit'].search([('user_id', '=', approver.user_id.id)], limit=1)
                if not limits:
                    continue
                if limits.app_to <= rec.amount:
                    lower_approvers.append(approver)
                elif limits.app_to > rec.amount:
                    higher_approvers.append((approver, limits.app_to))
            for approver in lower_approvers:
                approver.required = True
            if higher_approvers:
                higher_approvers.sort(key=lambda x: x[1])
                closest_match = higher_approvers[0][0]
                closest_match.required = True