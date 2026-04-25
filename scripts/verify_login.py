from time import sleep
import sys
import xmlrpc.client


URL = "http://localhost:8069"
DB = "italian_bistro"
USERNAME = "Maintre"
PASSWORD = "Titocalderon2026$"
TIMEOUT_SECONDS = 300


def authenticate():
    common = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/common")
    return common.authenticate(DB, USERNAME, PASSWORD, {})


def wait_for_login():
    elapsed = 0
    while elapsed < TIMEOUT_SECONDS:
        try:
            uid = authenticate()
            if uid:
                return uid
        except OSError:
            pass
        sleep(5)
        elapsed += 5
    raise TimeoutError("Odoo no respondió a tiempo o el login no fue válido.")


def verify_waitlist(uid: int):
    models = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/object")
    count = models.execute_kw(
        DB,
        uid,
        PASSWORD,
        "restaurant.waitlist",
        "search_count",
        [[]],
    )
    if count < 1:
        raise RuntimeError("El módulo de lista de espera no tiene registros demo.")

    data = models.execute_kw(
        DB,
        uid,
        PASSWORD,
        "restaurant.waitlist",
        "search_read",
        [[]],
        {"fields": ["name", "guest_name", "status"], "limit": 3},
    )
    return count, data


def main() -> int:
    try:
        uid = wait_for_login()
        count, samples = verify_waitlist(uid)
    except Exception as exc:  # noqa: BLE001
        print(f"VERIFICACION FALLIDA: {exc}")
        return 1

    print("VERIFICACION EXITOSA")
    print(f"Usuario autenticado: {USERNAME}")
    print(f"Registros demo encontrados: {count}")
    for sample in samples:
        print(f"- {sample['name']} | {sample['guest_name']} | {sample['status']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
