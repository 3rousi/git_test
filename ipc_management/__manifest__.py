# -*- coding: utf-8 -*-
{
    'name': "IPC Management",
    'summary': "A structured IPC (In-Process Control) management system.",
    'author': "Mostafa",
    'category': 'Manufacturing/Quality',
    'version': '1.0',
    'license': 'LGPL-3',
    'depends': ['mrp_workorder', 'quality_control'],
    'data': [
        'security/ir.model.access.csv',
        'views/ipc_test_category_views.xml',
        'views/ipc_test_type_views.xml',
        'views/ipc_check_views.xml',
        'views/mrp_bom_views.xml',
        'views/menus.xml',
    ],
    'installable': True,
    'application': True,
}