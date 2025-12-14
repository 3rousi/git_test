# -*- coding: utf-8 -*-
from odoo import models, fields

class IpcTestCategory(models.Model):
    _name = 'ipc.test.category'
    _description = 'IPC Test Category'

    name = fields.Char(string='Category Name', required=True)
    description = fields.Text(string='Description')