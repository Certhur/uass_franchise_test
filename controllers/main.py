from odoo import http
from odoo.http import request
#import json en caso de querer retornar JSON


class UassStudentController(http.Controller):

    @http.route(
        '/uass/test/students',
        type='json',#'http' en caso de querer retornar JSON
        methods=['GET'],
        csrf=False
    )
    def get_students(self, **kwargs):

        students = request.env['uass.student'].sudo().search([])

        data = []

        for student in students:
            data.append({
                'id': student.id,
                'student_name': student.name,
                'course_name': (
                    student.course_id.name
                    if student.course_id
                    else False
                ),
                'computed_franchise_name': (
                    student.computed_franchise_id.name
                    if student.computed_franchise_id
                    else False
                )
            })

        return data

        #Prueba realizada JSON
        #return request.make_response(
        #    json.dumps(data),
        #    headers=[
        #        ('Content-Type', 'application/json')
        #    ]
        #)