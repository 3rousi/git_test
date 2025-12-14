# -*- coding: utf-8 -*-
{
    'name': "Quality Check Customization",
    'summary': """ adding checked quantity to scrap location and subtracted it from received qty""",
    'description': """""",

    'author': "Tarek Ashry",
    'company': 'PC-Power',
    'website': 'https://www.pcpower-eg.com',

    'category': 'Customization',
    'version': '18.0.1.0',

    'depends': [
        'base',
        'quality_control',
        'stock'
    ],
    'data': [
        'views/quality_check_view.xml',
        'wizard/quality_check_wizard_view.xml',
    ],

    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}


