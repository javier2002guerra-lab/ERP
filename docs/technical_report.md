# Informe técnico - Implementación de Odoo para restaurante italiano

**Nombre completo:** Javier Guerra

## 1. Arquitectura local utilizada

La solución se implementó sobre una arquitectura local basada en contenedores con Docker Compose. Se utilizaron tres servicios principales:

- `db`: contenedor PostgreSQL 16 para almacenar la base de datos de Odoo.
- `odoo-init`: servicio de inicialización que crea la base de datos `italian_bistro` e instala automáticamente los módulos necesarios.
- `odoo`: contenedor principal donde se ejecuta Odoo 18 Community y se expone el sistema en `http://localhost:8069`.

Esta arquitectura permite separar la capa de aplicación de la capa de persistencia y facilita reiniciar, replicar o transportar el entorno completo a otra máquina.

## 2. Descripción corta de la instalación realizada

La instalación se realizó con Docker y Docker Compose a partir de la imagen oficial `odoo:18.0` y `postgres:16`. El archivo `docker-compose.yml` levanta la base de datos, ejecuta una inicialización automática y deja Odoo listo para ingresar con una base única llamada `italian_bistro`.

Además, se configuró un archivo `odoo.conf` que define la conexión con PostgreSQL, la ruta de addons personalizados, la base de datos por defecto y el filtro de base de datos para evitar ambigüedades al iniciar sesión.

## 3. Explicación de la personalización implementada

Se desarrolló el módulo `italian_restaurant_waitlist`, orientado a un restaurante italiano llamado **Trattoria Toscana**. La mejora funcional consiste en una lista de espera administrativa integrada al entorno de Restaurant / PoS.

La personalización permite:

- registrar clientes en espera
- indicar cuántos comensales integran la reserva
- controlar el estado del turno: en espera, llamado, ubicado o cancelado
- establecer un tiempo estimado de espera
- marcar prioridades para familias o clientes VIP
- registrar zona preferida, responsable de atención y solicitudes especiales
- visualizar alertas cuando el tiempo estimado ya fue superado

También se automatizó la creación del usuario funcional solicitado:

- Usuario: `Maintre`
- Contraseña: `Titocalderon2026$`

Y se cargaron registros de ejemplo para que la funcionalidad quede demostrable apenas inicia el sistema.

## 4. Resultado funcional alcanzado

Con la solución implementada se demuestra que:

- Odoo puede instalarse y ejecutarse localmente con contenedores
- Docker Compose permite orquestar una aplicación empresarial real
- la plataforma admite extensiones propias mediante addons
- la funcionalidad agregada es clara, útil y demostrable en una presentación

## 5. Enlace al video en Google Drive

**Pendiente de reemplazar por el enlace final del video**

## 6. Enlace al repositorio público de GitHub

**Pendiente de reemplazar por el enlace final del repositorio público**
