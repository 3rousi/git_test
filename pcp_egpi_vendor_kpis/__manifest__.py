# -*- coding: utf-8 -*-
{
    'name': "Vendor Certificates KPIs",
    'summary': """customize cycle vendor kpis needed in rfq Comparison  """,
    'description': """""",

    'author': "Tarek Ashry",
    'company': 'PC-Power',
    'website': 'https://www.pcpower-eg.com',

    'category': 'Customization',
    'version': '18.0.1.0',

    'depends': [
        'base',
        'purchase',
        'purchase_requisition',
        'product',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/vendor_kpi_view.xml',
        'views/supplierinfo_form_view.xml',
        'views/purchase_order_line_compare.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'pcp_egpi_vendor_kpis/static/src/js/purchase_order_line_compare_list_renderer_extended.js',
            'pcp_egpi_vendor_kpis/static/src/js/purchase_order_line_compare_list_view.js',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}


