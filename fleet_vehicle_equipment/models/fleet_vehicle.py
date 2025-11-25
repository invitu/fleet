# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models


class FleetVehicle(models.Model):
    _inherit = "fleet.vehicle"

    maintenance_equipment_id = fields.Many2one(
        "maintenance.equipment",
        "Maintenance Equipment",
    )
