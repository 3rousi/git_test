# -*- coding: utf-8 -*-
{
    'name': "Vendor Code Categories",
    'summary': """ create code for vendors depends on their categories code """,
    'description': """""",

    'author': "Tarek Ashry",
    'company': 'PC-Power',
    'website': 'https://www.pcpower-eg.com',

    'category': 'Customization',
    'version': '18.0.1.0',

    'depends': [
        'base',
        'account',
    ],
    'data': [
        "views/res_partner_category.xml",
        "views/res_partner_view.xml",
    ],

    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}


