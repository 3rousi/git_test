{
    'name': "PCP EGPI Sample Form",
    'summary': """Enhances the Quality Check module with additional fields and a custom report template.""",
    'description': """
        This module extends the existing Quality Check functionality by adding new fields 
        and a professionally designed sample form report.
    """,

    'author': "Abdullah Alarousi",
    'company': 'PC-Power',
    'website': 'https://www.pcpower-eg.com',

    'category': 'Customization',
    'version': '18.0.1.0',

    'depends': [
        'base',
        'quality_control',
    ],
    'data': [
        "data/sequence.xml",
        "views/quality_check.xml",
        "reports/paper_format.xml",
        "reports/report_quality_check_template.xml",
        "reports/report.xml",
    ],

    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
# -*- coding: utf-8 -*-
