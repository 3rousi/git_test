from odoo import models, fields, api



class ApprovalLimit(models.Model):
    _name = 'approval.limit'
    _description = 'Approval Limit'
    _rec_name = 'user_id'

    user_id = fields.Many2one('res.users', required=True)
    job_id = fields.Many2one('hr.job')
    app_to = fields.Float()



    @api.onchange('user_id')
    def _get_user_job_position(self):
        for rec in self:
            if rec.user_id:
                rec.job_id = rec.user_id.employee_id.job_id if rec.user_id.employee_id else False