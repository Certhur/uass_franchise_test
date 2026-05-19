
from odoo import models, fields

class UassFranchise(models.Model):
    _name = 'uass.franchise'
    _description = 'Sede'

    name = fields.Char(
        string = 'Nombre',
        required = True
    )