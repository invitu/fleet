# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

{
    "name": "Fleet Vehicle Equipment",
    "summary": "Links Fleet Vehicule to Maintenance Equipments.",
    "version": "18.0.1.0.0",
    "category": "Human Resources",
    "author": "INVITU, Odoo Community Association (OCA)",
    "website": "https://github.com/OCA/fleet",
    "license": "AGPL-3",
    "depends": ["fleet", "maintenance"],
    "data": [
        "views/fleet_vehicle_views.xml",
        "views/maintenance_equipment_views.xml",
    ],
    "installable": True,
    "auto_install": False,
}
