import base64
from datetime import timedelta
from pathlib import Path

from odoo import fields


LOGIN = "Maintre"
PASSWORD = "Titocalderon2026$"
ADDON_ROOT = Path(__file__).resolve().parent


def post_init_hook(env):
    user = _ensure_maintre_user(env)
    config = _ensure_pos_restaurant_setup(env)
    _ensure_restaurant_floors(env, config)
    _ensure_italian_menu(env)
    _seed_waitlist(env, user)


def _ensure_maintre_user(env):
    company = env.ref("base.main_company")
    user_model = env["res.users"].with_context(no_reset_password=True)
    group_ids = [
        env.ref("base.group_user").id,
        env.ref("point_of_sale.group_pos_user").id,
        env.ref("point_of_sale.group_pos_manager").id,
    ]
    groups_field_name = "group_ids" if "group_ids" in user_model._fields else "groups_id"
    vals = {
        "name": LOGIN,
        "login": LOGIN,
        "email": "maitre@trattoriatoscana.local",
        "password": PASSWORD,
        "notification_type": "inbox",
        "company_id": company.id,
        "company_ids": [(6, 0, [company.id])],
        "tz": "America/Guatemala",
    }
    vals[groups_field_name] = [(6, 0, group_ids)]

    user = user_model.search([("login", "=", LOGIN)], limit=1)
    if user:
        user.write(vals)
    else:
        user = user_model.create(vals)
    return user


def _seed_waitlist(env, user):
    waitlist_model = env["restaurant.waitlist"].sudo()
    if waitlist_model.search_count([]):
        return

    now = fields.Datetime.now()
    samples = [
        {
            "guest_name": "Lucia Bianchi",
            "phone": "+502 5555-1101",
            "party_size": 2,
            "arrival_time": now - timedelta(minutes=18),
            "estimated_wait_minutes": 20,
            "status": "waiting",
            "priority": "vip",
            "origin": "walk_in",
            "preferred_area": "window",
            "occasion": "date_night",
            "special_request": "Prefiere una mesa silenciosa para cena romantica.",
            "assigned_user_id": user.id,
        },
        {
            "guest_name": "Marco y Familia Rinaldi",
            "phone": "+502 5555-2202",
            "party_size": 4,
            "arrival_time": now - timedelta(minutes=10),
            "estimated_wait_minutes": 25,
            "status": "called",
            "priority": "family",
            "origin": "phone",
            "preferred_area": "salon",
            "occasion": "family_dinner",
            "special_request": "Necesitan una silla para nino y espacio para carriola.",
            "assigned_user_id": user.id,
        },
        {
            "guest_name": "Giulia Conti",
            "phone": "+502 5555-3303",
            "party_size": 3,
            "arrival_time": now - timedelta(minutes=32),
            "estimated_wait_minutes": 15,
            "status": "seated",
            "priority": "normal",
            "origin": "online",
            "preferred_area": "terrace",
            "occasion": "casual",
            "special_request": "Solicito recomendacion de pasta sin mariscos.",
            "assigned_user_id": user.id,
        },
    ]
    for values in samples:
        waitlist_model.create(values)


def _ensure_pos_restaurant_setup(env):
    company = env.ref("base.main_company")
    payment_method = _ensure_cash_payment_method(env, company)

    config = env["pos.config"].sudo().search([("name", "=", "Trattoria Toscana")], limit=1)
    if not config:
        config = env["pos.config"].sudo().create(
            {
                "name": "Trattoria Toscana",
                "company_id": company.id,
                "picking_type_id": _get_pos_picking_type(env, company).id,
                "module_pos_restaurant": True,
                "payment_method_ids": [(6, 0, [payment_method.id])],
            }
        )
    else:
        config.write(
            {
                "module_pos_restaurant": True,
                "payment_method_ids": [(4, payment_method.id)],
            }
        )
    return config


def _ensure_cash_payment_method(env, company):
    payment_method = env["pos.payment.method"].sudo().search(
        [("name", "=", "Efectivo"), ("company_id", "=", company.id)],
        limit=1,
    )
    if payment_method:
        return payment_method

    cash_journal = env["account.journal"].sudo().search(
        [("company_id", "=", company.id), ("type", "=", "cash")],
        limit=1,
    )
    vals = {
        "name": "Efectivo",
        "company_id": company.id,
        "payment_method_type": "none",
        "split_transactions": False,
    }
    if cash_journal:
        vals["journal_id"] = cash_journal.id

    return env["pos.payment.method"].sudo().create(vals)


def _get_pos_picking_type(env, company):
    picking_type = env["stock.picking.type"].sudo().search(
        [("company_id", "=", company.id), ("code", "=", "outgoing"), ("name", "=", "PoS Orders")],
        limit=1,
    )
    if not picking_type:
        picking_type = env["stock.picking.type"].sudo().search(
            [("company_id", "=", company.id), ("name", "=", "PoS Orders")],
            limit=1,
        )
    if not picking_type:
        raise ValueError("No se encontro el tipo de operacion de PoS Orders.")
    return picking_type


def _ensure_restaurant_floors(env, config):
    floors_spec = [
        {
            "name": "Salon Principal",
            "sequence": 1,
            "background_color": "rgb(234, 226, 214)",
            "background_asset": "static/img/main_floor.svg",
            "tables": [
                {"table_number": 1, "seats": 4, "shape": "square", "position_h": 560.0, "position_v": 120.0, "width": 88.0, "height": 88.0},
                {"table_number": 2, "seats": 4, "shape": "square", "position_h": 820.0, "position_v": 120.0, "width": 88.0, "height": 88.0},
                {"table_number": 3, "seats": 6, "shape": "square", "position_h": 1100.0, "position_v": 110.0, "width": 168.0, "height": 104.0},
                {"table_number": 4, "seats": 4, "shape": "square", "position_h": 560.0, "position_v": 320.0, "width": 88.0, "height": 88.0},
                {"table_number": 5, "seats": 4, "shape": "square", "position_h": 820.0, "position_v": 320.0, "width": 88.0, "height": 88.0},
                {"table_number": 6, "seats": 6, "shape": "square", "position_h": 1110.0, "position_v": 430.0, "width": 168.0, "height": 104.0},
                {"table_number": 7, "seats": 4, "shape": "square", "position_h": 560.0, "position_v": 520.0, "width": 88.0, "height": 88.0},
                {"table_number": 8, "seats": 4, "shape": "square", "position_h": 820.0, "position_v": 520.0, "width": 88.0, "height": 88.0},
                {"table_number": 9, "seats": 6, "shape": "square", "position_h": 180.0, "position_v": 690.0, "width": 168.0, "height": 104.0},
                {"table_number": 10, "seats": 4, "shape": "square", "position_h": 560.0, "position_v": 690.0, "width": 88.0, "height": 88.0},
                {"table_number": 11, "seats": 4, "shape": "square", "position_h": 820.0, "position_v": 690.0, "width": 88.0, "height": 88.0},
                {"table_number": 12, "seats": 6, "shape": "square", "position_h": 1110.0, "position_v": 690.0, "width": 168.0, "height": 104.0},
            ],
        },
        {
            "name": "Patio",
            "sequence": 2,
            "background_color": "rgb(240, 253, 244)",
            "background_asset": "static/img/patio_floor.svg",
            "tables": [
                {"table_number": 21, "seats": 2, "shape": "round", "position_h": 280.0, "position_v": 210.0, "width": 72.0, "height": 72.0},
                {"table_number": 22, "seats": 2, "shape": "round", "position_h": 690.0, "position_v": 210.0, "width": 72.0, "height": 72.0},
                {"table_number": 23, "seats": 4, "shape": "square", "position_h": 1080.0, "position_v": 210.0, "width": 92.0, "height": 92.0},
                {"table_number": 24, "seats": 4, "shape": "square", "position_h": 480.0, "position_v": 580.0, "width": 92.0, "height": 92.0},
                {"table_number": 25, "seats": 4, "shape": "square", "position_h": 900.0, "position_v": 580.0, "width": 92.0, "height": 92.0},
            ],
        },
    ]

    floor_model = env["restaurant.floor"].sudo()
    table_model = env["restaurant.table"].sudo()

    for floor_spec in floors_spec:
        floor = floor_model.search([("name", "=", floor_spec["name"])], limit=1)
        floor_vals = {
            "name": floor_spec["name"],
            "sequence": floor_spec["sequence"],
            "background_color": floor_spec["background_color"],
            "pos_config_ids": [(4, config.id)],
        }
        floor_vals.update(_build_floor_background_vals(floor_model, floor_spec["background_asset"]))
        if floor:
            floor.write(floor_vals)
        else:
            floor = floor_model.create(floor_vals)

        for table_spec in floor_spec["tables"]:
            table = table_model.search(
                [
                    ("floor_id", "=", floor.id),
                    ("table_number", "=", table_spec["table_number"]),
                ],
                limit=1,
            )
            table_vals = {
                **table_spec,
                "floor_id": floor.id,
            }
            if table:
                table.write(table_vals)
            else:
                table_model.create(table_vals)


def _build_floor_background_vals(floor_model, asset_relative_path):
    encoded = base64.b64encode((ADDON_ROOT / asset_relative_path).read_bytes())
    values = {}
    for field_name in ("background_image", "floor_background_image"):
        if field_name in floor_model._fields:
            values[field_name] = encoded
    return values


def _ensure_italian_menu(env):
    pos_category_model = env["pos.category"].sudo()
    product_model = env["product.template"].sudo()
    product_fields = product_model._fields
    product_category = _ensure_product_category(env)
    unit = env.ref("uom.product_uom_unit")

    menu = {
        "Antipasti": [
            ("Bruschetta Classica", 8.50),
            ("Arancini Siciliani", 9.00),
            ("Carpaccio di Manzo", 12.00),
        ],
        "Pizzas": [
            ("Pizza Margherita", 11.00),
            ("Pizza Prosciutto e Funghi", 15.50),
            ("Pizza Quattro Formaggi", 14.00),
        ],
        "Pastas": [
            ("Spaghetti Carbonara", 13.00),
            ("Fettuccine Alfredo", 13.50),
            ("Lasagna della Casa", 14.50),
        ],
        "Dolci": [
            ("Tiramisu Tradizionale", 6.50),
            ("Panna Cotta al Limone", 6.00),
        ],
        "Bevande": [
            ("Espresso Italiano", 3.00),
            ("San Pellegrino", 4.50),
            ("Limonata della Casa", 4.00),
            ("Chianti por copa", 7.50),
        ],
    }

    for category_name, products in menu.items():
        pos_category = pos_category_model.search([("name", "=", category_name)], limit=1)
        if not pos_category:
            pos_category = pos_category_model.create({"name": category_name})

        for product_name, price in products:
            product = product_model.search([("name", "=", product_name)], limit=1)
            vals = {
                "name": product_name,
                "type": "consu",
                "categ_id": product_category.id,
                "uom_id": unit.id,
                "list_price": price,
            }
            optional_vals = {
                "tracking": "none",
                "service_tracking": "no",
                "uom_po_id": unit.id,
                "available_in_pos": True,
                "sale_ok": True,
                "purchase_ok": False,
                "pos_categ_ids": [(6, 0, [pos_category.id])],
            }
            for field_name, field_value in optional_vals.items():
                if field_name in product_fields:
                    vals[field_name] = field_value
            if product:
                product.write(vals)
            else:
                product_model.create(vals)


def _ensure_product_category(env):
    parent = env["product.category"].sudo().search([("name", "=", "Saleable")], limit=1)
    category = env["product.category"].sudo().search([("name", "=", "Menu Italiano")], limit=1)
    vals = {"name": "Menu Italiano"}
    if parent:
        vals["parent_id"] = parent.id
    if category:
        category.write(vals)
        return category
    return env["product.category"].sudo().create(vals)
