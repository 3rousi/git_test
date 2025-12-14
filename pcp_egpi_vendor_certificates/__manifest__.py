# -*- coding: utf-8 -*-
{
    'name': "Vendor Certificates Customization",
    'summary': """  customize certificate module, warning and blocked po depends on expiration date """,
    'description': """""",

    'author': "Tarek Ashry",
    'company': 'PC-Power',
    'website': 'https://www.pcpower-eg.com',

    'category': 'Customization',
    'version': '18.0.1.0',

    'depends': [
        'base',
        'account',
        'purchase',
    ],
    'data': [
        "security/ir.model.access.csv",
        "views/vendor_certificate_view.xml",
        "views/res_partner_view.xml",
        "views/purchase_order_view.xml",
    ],

    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}


