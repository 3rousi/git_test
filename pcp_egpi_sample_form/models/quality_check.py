from odoo import fields, models, api


class QualityCheck(models.Model):
    _inherit = 'quality.check'

    effective_date = fields.Datetime(string="Effective Date", related='picking_id.date_done')
    review_date = fields.Datetime(default=fields.Datetime.now)
    version_no = fields.Char(string='Version No.', readonly=True, default='New')
    department_id = fields.Many2one('hr.department', related='employee_id.department_id', string="Department", readonly=False, store=True)
    report_no = fields.Char(string='Report No.')
    check_date = fields.Date()
    batch_code = fields.Char(string='B.No/QC.No/Code')
    product_type = fields.Selection([
        ('method', 'Method'),
        ('instrument', 'Instrument'),
        ('raw_material', 'Raw Material'),
        ('intermediate', 'Intermediate'),
        ('finished_product', 'Finished Product'),
        ('other', 'Other')
    ], string='Type of Product')
    deviation_description = fields.Html(string='Description of Deviation Case')
    category_deviation = fields.Selection([
        ('minor', 'Minor'),
        ('major', 'Major'),
        ('critical', 'Critical')
    ])
    direction_deviation = fields.Html()
    investigation_analysis = fields.Html(string='Investigation and Root Cause Analysis')
    root_cause_type = fields.Selection([
        ('machine', 'Machine'),
        ('material', 'Material'),
        ('man', 'Man'),
        ('document', 'Document'),
        ('measurement', 'Measurement'),
        ('method', 'Method/Process'),
        ('system_failure', 'System Failure'),
        ('other', 'Other')
    ], string='Type of Root Cause')

    @api.model
    def create(self, vals):
        if vals.get('version_no', 'New') == 'New':
            vals['version_no'] = self.env['ir.sequence'].next_by_code('egpi.quality.check') or 'New'
        return super(QualityCheck, self).create(vals)
