# Odoo ERP para restaurante italiano con Docker Compose

Este proyecto instala **Odoo 19 Community** de forma local usando **Docker** y **Docker Compose**, e incorpora una personalizacion funcional para un restaurante italiano: una **lista de espera operativa para la trattoria** dentro del ecosistema de Restaurant / PoS.

La implementacion incluye un **Salon Principal visual** inspirado en el plano de referencia del restaurante, con cocina lateral, recepcion y distribucion de mesas dentro del modulo Restaurant / PoS.

## Arquitectura local

- **`db`**: contenedor `postgres:15` para la base de datos de Odoo.
- **`odoo-init`**: contenedor de inicializacion que crea la base `italian_bistro` e instala `point_of_sale`, `pos_restaurant` y el addon personalizado.
- **`odoo-post-setup`**: contenedor de ajuste final que crea o corrige el PoS del restaurante una vez que Odoo 19 termina de instalar modulos.
- **`web`**: contenedor principal con Odoo publicado en `http://localhost:8069`.
- **`odoo_pg_pass`**: archivo local usado como secret de Docker para la contrasena de PostgreSQL.
- **`addons/italian_restaurant_waitlist`**: modulo propio con vistas, permisos, logica de negocio, datos semilla y creacion automatica del usuario solicitado.

## Personalizacion implementada

Se creo el modulo **`italian_restaurant_waitlist`**, orientado a una trattoria italiana. La mejora agrega:

- gestion de clientes en espera
- plano visual del `Salon Principal` y del `Patio`
- control de estado: `En espera`, `Llamado`, `Ubicado`, `Cancelado`
- prioridad para familias o clientes VIP
- tiempo estimado de espera y alerta visual para registros retrasados
- zona preferida del salon
- responsable de atencion
- datos demo listos para mostrar en la entrega

## Credenciales funcionales

- URL: `http://localhost:8069`
- Base de datos: `italian_bistro`
- Usuario: `Maintre`
- Contrasena: `Titocalderon2026$`

## Como levantar el proyecto

```powershell
docker compose up -d
```

La primera ejecucion puede tardar varios minutos porque Odoo debe instalar modulos y preparar la base de datos.

## Como verificar el login y la personalizacion

Cuando Odoo este arriba, ejecuta:

```powershell
python .\scripts\verify_login.py
```

La verificacion comprueba:

- que el usuario `Maintre` puede autenticarse por XML-RPC
- que existe la base `italian_bistro`
- que el modelo `restaurant.waitlist` esta disponible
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
|-- odoo_pg_pass
`-- docker-compose.yml
```

## Comandos utiles

Apagar servicios:

```powershell
docker compose down
```

Ver logs:

```powershell
docker compose logs -f web
```

Reinicializar desde cero eliminando volumenes:

```powershell
docker compose down -v
docker compose up -d
```

## Nota sobre secrets

El archivo `odoo_pg_pass` contiene la contrasena local de PostgreSQL usada por Docker secrets en este entorno academico. Si vas a publicar el proyecto o moverlo a otro entorno, reemplazalo por una contrasena distinta.

## Entregable academico

El documento tecnico base esta en:

- `docs/technical_report.md`
- `docs/technical_report.pdf`

Documentos de apoyo para grabar el video:

- `docs/video_recording_guide.md`
- `docs/video_recording_guide.pdf`

Si quieres personalizar el nombre completo o actualizar los enlaces finales del video y del repositorio, solo edita `docs/technical_report.md` y vuelve a ejecutar:

```powershell
python .\scripts\generate_report_pdf.py
```
