from odoo import models, fields

class UassCourse(models.Model):
    _name = 'uass.course'
    _description = 'Cursos'

    name = fields.Char(
        string = 'Nombre',
        required = True
    )

    parent_id = fields.Many2one(
        'uass.course',
        string = 'Carrera Padre'
    )


    franchise_id = fields.Many2one(
        'uass.franchise',
        string = 'Sede'
    )

