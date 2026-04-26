{
    "name": "Italian Restaurant Waitlist",
    "summary": "Lista de espera operativa para una trattoria en Odoo Restaurant",
    "version": "19.0.1.0.0",
    "category": "Point of Sale",
    "author": "OpenAI Codex",
    "website": "https://github.com",
    "license": "LGPL-3",
    "depends": [
        "point_of_sale",
        "pos_restaurant",
    ],
    "data": [
        "security/ir.model.access.csv",
        "data/ir_sequence_data.xml",
        "views/restaurant_waitlist_views.xml",
        "views/restaurant_waitlist_menu.xml",
    ],
    "application": True,
    "installable": True,
    "post_init_hook": "post_init_hook",
}
