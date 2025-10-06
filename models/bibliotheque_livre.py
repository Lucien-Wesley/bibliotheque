from odoo import models, fields


class Livre(models.Model):
    _name = "bibliotheque.livre"
    _description = "Livre"

    name = fields.Char(string="Nom du livre")
    pub_date = fields.Date(string="Date du livre")
    avaible = fields.Boolean(string="Disponible", default=True)
    price = fields.Float(string="Prix du livre")
    active = fields.Boolean(string="Actif", default=True)
