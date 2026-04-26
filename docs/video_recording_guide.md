# Guion y paso a paso para grabar el video

## 1. Objetivo del video

En este video debo demostrar que realice una instalacion local de Odoo con Docker y Docker Compose, que el sistema funciona correctamente, y que implemente una personalizacion funcional real para un restaurante italiano.

## 2. Resumen corto para leer al inicio

Hola, mi nombre es Javier Guerra. En esta demostracion presento una implementacion local de Odoo 19 Community utilizando Docker y Docker Compose. La solucion incluye una base de datos PostgreSQL, un contenedor de inicializacion, un contenedor de ajuste final y un contenedor principal web.

Sobre esta instalacion implemente una personalizacion funcional para un restaurante italiano llamado Trattoria Toscana. La mejora principal consiste en una lista de espera operativa dentro del modulo de restaurante, junto con un Salon Principal visual y un Patio configurados en el Punto de Venta.

Con esta practica demuestro que puedo instalar y ejecutar un ERP real, utilizar contenedores para levantar una aplicacion empresarial, comprender la estructura general de Odoo, modificar un modulo con una extension propia y documentar tecnicamente el proceso realizado.

## 3. Checklist de requisitos que debo cubrir en el video

- Mostrar que Odoo esta instalado localmente con Docker.
- Mostrar el archivo `docker-compose.yml`.
- Mostrar que los servicios levantan correctamente.
- Mostrar que Odoo funciona en `http://localhost:8069`.
- Mostrar la personalizacion funcional del modulo.
- Mostrar el usuario `Maintre` y el acceso al sistema.
- Mostrar el PoS del restaurante con `Salon Principal` y `Patio`.
- Mostrar la lista de espera italiana.
- Mostrar el README y la documentacion tecnica.
- Mostrar el repositorio publico de GitHub.

## 4. Paso a paso exacto para grabar

### Parte A. Presentacion del repositorio

1. Abre el repositorio local en el explorador o en VS Code.
2. Muestra estos archivos:
   - `docker-compose.yml`
   - `README.md`
   - `addons/italian_restaurant_waitlist`
   - `docs/technical_report.pdf`
3. Di:
   - "Aqui se encuentra el compose de Odoo 19 con PostgreSQL 15."
   - "Aqui esta el addon personalizado del restaurante italiano."
   - "Aqui esta la documentacion tecnica solicitada."

### Parte B. Mostrar la arquitectura local

1. Abre una terminal en la raiz del proyecto.
2. Ejecuta:

```powershell
docker compose ps
```

3. Di:
   - "Estos son los servicios de la arquitectura local: base de datos, inicializacion, post-configuracion y servicio web."
   - "Esto demuestra que estoy usando Docker y Docker Compose para levantar la aplicacion empresarial."

### Parte C. Mostrar el archivo compose

1. Abre `docker-compose.yml`.
2. Explica brevemente:
   - `db` usa `postgres:15`
   - `odoo-init` instala modulos y crea la base
   - `odoo-post-setup` termina de configurar el restaurante
   - `web` publica Odoo en el puerto `8069`
   - `odoo_pg_pass` se usa como secret local

### Parte D. Abrir Odoo y demostrar login

1. Abre el navegador en:

```text
http://localhost:8069
```

2. Si te pide login, usa:
   - Usuario: `Maintre`
   - Contrasena: `Titocalderon2026$`
3. Di:
   - "Estoy ingresando con el usuario funcional solicitado para la demostracion."

### Parte E. Mostrar el restaurante y el menu

1. En Odoo, abre el menu de aplicaciones.
2. Entra a `Point of Sale`.
3. Abre `Trattoria Toscana`.
4. Muestra que existen los pisos:
   - `Salon Principal`
   - `Patio`
5. En el `Salon Principal`, muestra:
   - la distribucion visual del plano
   - las mesas numeradas
6. Luego muestra productos del menu:
   - `Pizza Margherita`
   - `Spaghetti Carbonara`
   - `Lasagna della Casa`
   - `Tiramisu Tradizionale`
   - `Espresso Italiano`
7. Di:
   - "Aqui se observa la configuracion del restaurante italiano y su menu cargado para PoS."

### Parte F. Mostrar la personalizacion principal

1. Desde `Point of Sale`, entra a `Trattoria Toscana > Lista de espera`.
2. Muestra los registros demo.
3. Explica:
   - estados: espera, llamado, ubicado, cancelado
   - prioridad VIP o familia
   - tiempo estimado de espera
   - responsable y zona preferida
4. Di:
   - "Esta es la extension funcional desarrollada sobre Odoo. No es solo instalacion: es una mejora real y demostrable."

### Parte G. Verificacion tecnica

1. Vuelve a la terminal.
2. Ejecuta:

```powershell
python .\scripts\verify_login.py
```

3. Lee el resultado en pantalla y di:
   - "La verificacion confirma que el usuario autentica correctamente y que la personalizacion esta disponible."

### Parte H. Documentacion y cierre

1. Abre `README.md`.
2. Muestra que incluye:
   - instalacion
   - ejecucion
   - descripcion del cambio
3. Abre `docs/technical_report.pdf`.
4. Di:
   - "Aqui esta el documento tecnico con la arquitectura, la instalacion y la personalizacion implementada."

### Parte I. Repositorio publico

1. Abre el repositorio de GitHub:

```text
https://github.com/javier2002guerra-lab/ERP
```

2. Muestra:
   - `docker-compose.yml`
   - addon personalizado
   - README
   - documentacion
3. Di:
   - "Este es el repositorio publico solicitado para la entrega."

## 5. Cierre recomendado para leer

En conclusion, esta implementacion cumple con los requerimientos de la tarea porque instala Odoo localmente con Docker y Docker Compose, ejecuta un ERP real de forma funcional, incorpora una extension sobre el modulo de restaurante y documenta tecnicamente la solucion. Ademas, el sistema queda demostrable con un restaurante italiano configurado, un plano visual del Salon Principal, un menu cargado y una lista de espera operativa.
