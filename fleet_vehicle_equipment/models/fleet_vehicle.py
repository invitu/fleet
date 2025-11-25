# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, fields, models


class FleetVehicle(models.Model):
    _inherit = "fleet.vehicle"

    maintenance_equipment_id = fields.Many2one(
        "maintenance.equipment",
        "Maintenance Equipment",
    )
    fleet_vehicle_ids = fields.One2many("maintenance.equipment", "fleet_vehicle_id")

    @api.depends("fleet_vehicle_ids")
    def compute_vehicle(self):
        if len(self.fleet_vehicle_ids) > 0:
            self.maintenance_equipment_id = self.fleet_vehicle_ids[0]

    def vehicle_inverse(self):
        if len(self.fleet_vehicle_ids) > 0:
            # delete previous reference
            vehicle = self.env["maintenance.equipment"].browse(
                self.fleet_vehicle_ids[0].id
            )
            vehicle.fleet_vehicle_id = False
        # set new reference
        self.maintenance_equipment.fleet_vehicle_id = self
