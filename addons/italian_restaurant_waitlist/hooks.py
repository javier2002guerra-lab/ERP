from datetime import timedelta

from odoo import fields


LOGIN = "Maintre"
PASSWORD = "Titocalderon2026$"


def post_init_hook(env):
    user = _ensure_maintre_user(env)
    _seed_waitlist(env, user)


def _ensure_maintre_user(env):
    company = env.ref("base.main_company")
    user_model = env["res.users"].with_context(no_reset_password=True)
    group_ids = [
        env.ref("base.group_user").id,
        env.ref("point_of_sale.group_pos_user").id,
        env.ref("point_of_sale.group_pos_manager").id,
    ]
    vals = {
        "name": LOGIN,
        "login": LOGIN,
        "email": "maitre@trattoriatoscana.local",
        "password": PASSWORD,
        "notification_type": "inbox",
        "company_id": company.id,
        "company_ids": [(6, 0, [company.id])],
        "groups_id": [(6, 0, group_ids)],
        "tz": "America/Guatemala",
    }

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
            "special_request": "Prefiere una mesa silenciosa para cena romántica.",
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
            "special_request": "Necesitan una silla para niño y espacio para carriola.",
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
            "special_request": "Solicitó recomendación de pasta sin mariscos.",
            "assigned_user_id": user.id,
        },
    ]
    for values in samples:
        waitlist_model.create(values)
