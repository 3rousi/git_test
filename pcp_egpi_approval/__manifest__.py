# -*- coding: utf-8 -*-
{
    'name': "Approval Customization",
    'summary': """ Add approval limits to approvers """,
    'description': """ """,

    'author': "Tarek Ashry",
    'company': 'PC-Power',
    'website': 'https://www.pcpower-eg.com',

    'category': 'Customization',
    'version': '18.0.1.0',

    'depends': [
        'base',
        'approvals_purchase',
        'hr'
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/user_approval_limit_view.xml',
        'views/approval_request_view.xml',
    ],

    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}


