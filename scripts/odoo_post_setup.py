from odoo.addons.italian_restaurant_waitlist.hooks import (
    _ensure_italian_menu,
    _ensure_maintre_user,
    _ensure_pos_restaurant_setup,
    _ensure_restaurant_floors,
    _seed_waitlist,
)


user = _ensure_maintre_user(env)
config = _ensure_pos_restaurant_setup(env)
_ensure_restaurant_floors(env, config)

# Link every restaurant floor except the generic default one to the PoS.
restaurant_floors = env["restaurant.floor"].sudo().search(
    [("name", "!=", "My Company")],
    order="id",
)
if restaurant_floors:
    config.write(
        {
            "module_pos_restaurant": True,
            "floor_ids": [(6, 0, restaurant_floors.ids)],
        }
    )

_ensure_italian_menu(env)
_seed_waitlist(env, user)
env.cr.commit()

print(
    {
        "user": user.login,
        "pos_config": config.name,
        "floors": restaurant_floors.mapped("name"),
        "waitlist_count": env["restaurant.waitlist"].sudo().search_count([]),
    }
)
