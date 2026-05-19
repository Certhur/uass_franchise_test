{
    'name' : 'UASS Franchise Test',
    'version': '15.0.1.0.0',
    'summary': 'Prueba técnica - Ivan Florentin',
    'author': 'Ivan',
    'category': 'Education',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/franchise_views.xml',
        'views/course_views.xml',
        'views/student_views.xml',
        'views/menu_views.xml',
    ],
    'installable': True,
    'application': True,
}