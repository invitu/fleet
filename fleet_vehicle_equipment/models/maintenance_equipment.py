
from odoo import models, fields


class MaintenanceEquipment(models.Model):
    _inherit = 'maintenance.equipment'

    fleet_vehicle_id = fields.Many2one('fleet.vehicle', string='Vehicle')
