from datetime import timedelta

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class RestaurantWaitlist(models.Model):
    _name = "restaurant.waitlist"
    _description = "Lista de espera para restaurante italiano"
    _order = "arrival_time asc, id asc"

    name = fields.Char(
        string="Referencia",
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _("Nuevo"),
    )
    guest_name = fields.Char(string="Cliente", required=True)
    phone = fields.Char(string="Teléfono")
    party_size = fields.Integer(string="Comensales", required=True, default=2)
    arrival_time = fields.Datetime(
        string="Hora de llegada",
        required=True,
        default=fields.Datetime.now,
    )
    estimated_wait_minutes = fields.Integer(
        string="Espera estimada (min)",
        default=15,
    )
    expected_seating_time = fields.Datetime(
        string="Hora estimada de mesa",
        compute="_compute_expected_seating_time",
        store=True,
    )
    status = fields.Selection(
        [
            ("waiting", "En espera"),
            ("called", "Llamado"),
            ("seated", "Ubicado"),
            ("cancelled", "Cancelado"),
        ],
        string="Estado",
        default="waiting",
        required=True,
    )
    priority = fields.Selection(
        [
            ("normal", "Normal"),
            ("family", "Familia"),
            ("vip", "VIP"),
        ],
        string="Prioridad",
        default="normal",
        required=True,
    )
    origin = fields.Selection(
        [
            ("walk_in", "Walk-in"),
            ("phone", "Teléfono"),
            ("online", "Online"),
        ],
        string="Origen",
        default="walk_in",
        required=True,
    )
    preferred_area = fields.Selection(
        [
            ("salon", "Salón principal"),
            ("terrace", "Terraza"),
            ("window", "Ventana"),
            ("bar", "Barra"),
        ],
        string="Zona preferida",
    )
    occasion = fields.Selection(
        [
            ("casual", "Casual"),
            ("date_night", "Cena romántica"),
            ("family_dinner", "Cena familiar"),
            ("birthday", "Cumpleaños"),
            ("business", "Negocios"),
        ],
        string="Ocasión",
        default="casual",
    )
    table_id = fields.Many2one("restaurant.table", string="Mesa asignada")
    floor_id = fields.Many2one(
        "restaurant.floor",
        string="Piso",
        related="table_id.floor_id",
        readonly=True,
        store=True,
    )
    assigned_user_id = fields.Many2one(
        "res.users",
        string="Responsable",
        default=lambda self: self.env.user,
    )
    allergies = fields.Text(string="Alergias")
    special_request = fields.Text(string="Solicitud especial")
    notes = fields.Text(string="Notas internas")
    company_id = fields.Many2one(
        "res.company",
        string="Compañía",
        default=lambda self: self.env.company,
        required=True,
    )
    is_delayed = fields.Boolean(
        string="Fuera del tiempo estimado",
        compute="_compute_is_delayed",
        search="_search_is_delayed",
    )

    @api.depends("arrival_time", "estimated_wait_minutes")
    def _compute_expected_seating_time(self):
        for record in self:
            if record.arrival_time:
                record.expected_seating_time = record.arrival_time + timedelta(
                    minutes=record.estimated_wait_minutes
                )
            else:
                record.expected_seating_time = False

    def _compute_is_delayed(self):
        now = fields.Datetime.now()
        for record in self:
            record.is_delayed = bool(
                record.status == "waiting"
                and record.expected_seating_time
                and record.expected_seating_time < now
            )

    def _search_is_delayed(self, operator, value):
        if operator not in ("=", "!="):
            raise ValidationError(_("Solo se soportan comparaciones directas para retraso."))

        expected_value = bool(value)
        domain = [
            ("status", "=", "waiting"),
            ("expected_seating_time", "<", fields.Datetime.now()),
        ]
        is_positive_check = (operator == "=" and expected_value) or (
            operator == "!=" and not expected_value
        )
        if is_positive_check:
            return domain
        return [
            "|",
            ("status", "!=", "waiting"),
            ("expected_seating_time", ">=", fields.Datetime.now()),
        ]

    @api.constrains("party_size")
    def _check_party_size(self):
        for record in self:
            if record.party_size <= 0:
                raise ValidationError(
                    _("La cantidad de comensales debe ser mayor que cero.")
                )

    @api.constrains("estimated_wait_minutes")
    def _check_estimated_wait_minutes(self):
        for record in self:
            if record.estimated_wait_minutes < 0:
                raise ValidationError(
                    _("La espera estimada no puede ser negativa.")
                )

    @api.model_create_multi
    def create(self, vals_list):
        sequence = self.env["ir.sequence"]
        for vals in vals_list:
            if not vals.get("name") or vals["name"] == _("Nuevo"):
                vals["name"] = sequence.next_by_code("restaurant.waitlist") or _("Nuevo")
        return super().create(vals_list)

    def action_mark_called(self):
        self.write({"status": "called"})

    def action_mark_seated(self):
        self.write({"status": "seated"})

    def action_reset_to_waiting(self):
        self.write({"status": "waiting"})

    def action_cancel(self):
        self.write({"status": "cancelled"})
