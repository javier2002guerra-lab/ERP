# Informe tecnico - Implementacion de Odoo para restaurante italiano

**Nombre completo:** Javier Guerra

## 1. Arquitectura local utilizada

La solucion se implemento sobre una arquitectura local basada en contenedores con Docker Compose. Se utilizaron tres servicios principales:

- `db`: contenedor PostgreSQL 15 para almacenar la base de datos de Odoo.
- `odoo-init`: servicio de inicializacion que crea la base de datos `italian_bistro` e instala automaticamente los modulos necesarios.
- `odoo-post-setup`: servicio de ajuste final que completa la configuracion funcional del restaurante sobre Odoo 19 despues de instalar los modulos.
- `web`: contenedor principal donde se ejecuta Odoo 19 Community y se expone el sistema en `http://localhost:8069`.

Adicionalmente, se utilizo un secret local de Docker llamado `postgresql_password`, respaldado por el archivo `odoo_pg_pass`, para entregar de forma mas ordenada la contrasena de PostgreSQL a los contenedores.

Esta arquitectura permite separar la capa de aplicacion de la capa de persistencia y facilita reiniciar, replicar o transportar el entorno completo a otra maquina.

## 2. Descripcion corta de la instalacion realizada

La instalacion se realizo con Docker y Docker Compose a partir de la imagen oficial `odoo:19.0` y `postgres:15`. El archivo `docker-compose.yml` levanta la base de datos, ejecuta una inicializacion automatica y deja Odoo listo para ingresar con una base unica llamada `italian_bistro`.

Ademas, se configuro un archivo `odoo.conf` que define la conexion con PostgreSQL, la ruta de addons personalizados, la base de datos por defecto y el filtro de base de datos para evitar ambiguedades al iniciar sesion.

## 3. Explicacion de la personalizacion implementada

Se desarrollo el modulo `italian_restaurant_waitlist`, orientado a un restaurante italiano llamado **Trattoria Toscana**. La mejora funcional consiste en una lista de espera administrativa integrada al entorno de Restaurant / PoS.

La personalizacion permite:

- configurar visualmente el `Salon Principal` y el `Patio` del restaurante
- registrar clientes en espera
- indicar cuantos comensales integran la reserva
- controlar el estado del turno: en espera, llamado, ubicado o cancelado
- establecer un tiempo estimado de espera
- marcar prioridades para familias o clientes VIP
- registrar zona preferida, responsable de atencion y solicitudes especiales
- visualizar alertas cuando el tiempo estimado ya fue superado

Tambien se automatizo la creacion del usuario funcional solicitado:

- Usuario: `Maintre`
- Contrasena: `Titocalderon2026$`

Y se cargaron registros de ejemplo para que la funcionalidad quede demostrable apenas inicia el sistema.

## 4. Resultado funcional alcanzado

Con la solucion implementada se demuestra que:

- Odoo puede instalarse y ejecutarse localmente con contenedores
- Docker Compose permite orquestar una aplicacion empresarial real
- la plataforma admite extensiones propias mediante addons
- la funcionalidad agregada es clara, util y demostrable en una presentacion

## 5. Enlace al video en Google Drive

**Pendiente de reemplazar por el enlace final del video**

## 6. Enlace al repositorio publico de GitHub

https://github.com/javier2002guerra-lab/ERP
