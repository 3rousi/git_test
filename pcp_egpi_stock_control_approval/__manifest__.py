# -*- coding: utf-8 -*-
{
    'name': "Stock Control Approval",
    'summary': """handle stock control approval cycle""",
    'description': """ """,

    'author': "Tarek Ashry",
    'company': 'PC-Power',
    'website': 'https://www.pcpower-eg.com',

    'category': 'Customization',
    'version': '18.0.1.0',

    'depends': [
        'base',
        'stock',
        'quality_control'
    ],
    'data': [
        'security/security.xml',
        'views/stock_picking_view.xml',
    ],

    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}


