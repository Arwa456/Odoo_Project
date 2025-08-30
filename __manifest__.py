{
    'name': 'SchoolStudent ',
    'version': '1.0',
    'summary': '',
    'sequence': -1,
    'description': """ Student Odoo module  """,
    'category': 'School',
    'depends': ['base'],
    'data': [
        'views/student_view.xml',
        'security/ir.model.access.csv',
        # 'views/res_partner.xml'
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
