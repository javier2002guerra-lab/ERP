# Odoo ERP para restaurante italiano con Docker Compose

Este proyecto instala **Odoo 18 Community** de forma local usando **Docker** y **Docker Compose**, e incorpora una personalización funcional para un restaurante italiano: una **lista de espera operativa para la trattoria** dentro del ecosistema de Restaurant / PoS.

## Arquitectura local

- **`db`**: contenedor `postgres:16` para la base de datos de Odoo.
- **`odoo-init`**: contenedor de inicialización que crea la base `italian_bistro` e instala `point_of_sale`, `pos_restaurant` y el addon personalizado.
- **`odoo`**: contenedor principal con Odoo publicado en `http://localhost:8069`.
- **`addons/italian_restaurant_waitlist`**: módulo propio con vistas, permisos, lógica de negocio, datos semilla y creación automática del usuario solicitado.

## Personalización implementada

Se creó el módulo **`italian_restaurant_waitlist`**, orientado a una trattoria italiana. La mejora agrega:

- gestión de clientes en espera
- control de estado: `En espera`, `Llamado`, `Ubicado`, `Cancelado`
- prioridad para familias o clientes VIP
- tiempo estimado de espera y alerta visual para registros retrasados
- zona preferida del salón
- responsable de atención
- datos demo listos para mostrar en la entrega

## Credenciales funcionales

- URL: `http://localhost:8069`
- Base de datos: `italian_bistro`
- Usuario: `Maintre`
- Contraseña: `Titocalderon2026$`

## Cómo levantar el proyecto

```powershell
docker compose up -d
```

La primera ejecución puede tardar varios minutos porque Odoo debe instalar módulos y preparar la base de datos.

## Cómo verificar el login y la personalización

Cuando Odoo esté arriba, ejecuta:

```powershell
python .\scripts\verify_login.py
```

La verificación comprueba:

- que el usuario `Maintre` puede autenticarse por XML-RPC
- que existe la base `italian_bistro`
- que el modelo `restaurant.waitlist` está disponible
- que se cargaron registros demo de la trattoria

## Estructura principal

```text
.
|-- addons/
|   `-- italian_restaurant_waitlist/
|-- config/
|   `-- odoo.conf
|-- docs/
|   |-- technical_report.md
|   `-- technical_report.pdf
|-- scripts/
|   |-- generate_report_pdf.py
|   `-- verify_login.py
`-- docker-compose.yml
```

## Comandos útiles

Apagar servicios:

```powershell
docker compose down
```

Ver logs:

```powershell
docker compose logs -f odoo
```

Reinicializar desde cero eliminando volúmenes:

```powershell
docker compose down -v
docker compose up -d
```

## Entregable académico

El documento técnico base está en:

- `docs/technical_report.md`
- `docs/technical_report.pdf`

Si quieres personalizar el nombre completo o actualizar los enlaces finales del video y del repositorio, solo edita `docs/technical_report.md` y vuelve a ejecutar:

```powershell
python .\scripts\generate_report_pdf.py
```
