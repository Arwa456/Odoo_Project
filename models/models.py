from odoo import fields, models

class Student(models.Model):
    _name = "wb.student"
    _description = "this is student profile"


    name= fields.Char("Name")
