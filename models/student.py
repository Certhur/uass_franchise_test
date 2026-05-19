from odoo import models, fields, api


class UassStudent(models.Model):
    _name = 'uass.student'
    _description = 'Estudiante'

    name = fields.Char(
        string = 'Nombre',
        required = True 
    )

    course_id = fields.Many2one(
        'uass.course',
        string='Carrera',
        required=True
    )

    admission_franchise_id = fields.Many2one(
        'uass.franchise',
        string='Sede Admisión'
    )

    computed_franchise_id = fields.Many2one(
        'uass.franchise',
        string='Sede Calculada',
        compute='_compute_franchise_id',
        store=True
    )

    @api.depends(
        'course_id',
        'course_id.parent_id',
        'course_id.parent_id.franchise_id',
        'course_id.franchise_id',
        'admission_franchise_id'
    )

    def _compute_franchise_id(self):

        for student in self:

            computed_franchise = False

            if (
                student.course_id
                and student.course_id.parent_id
                and student.course_id.parent_id.franchise_id
            ):
                computed_franchise = (
                    student.course_id.parent_id.franchise_id
                )
            elif (
                student.course_id
                and student.course_id.franchise_id
            ):
                computed_franchise = (
                    student.course_id.franchise_id
                )
            elif student.admission_franchise_id:
                computed_franchise = (
                    student.admission_franchise_id
                )

            student.computed_franchise_id = computed_franchise