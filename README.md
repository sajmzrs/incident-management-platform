# Plataforma de Gestión de Incidentes TI

Aplicación web para registrar, asignar, priorizar, investigar, escalar y resolver incidentes tecnológicos. El proyecto se desarrolla de forma progresiva como parte de un portafolio de Ingeniería en Sistemas.

## Estado del proyecto

**Fase 1: configuración inicial del repositorio.**

En esta fase se establece el esqueleto del proyecto y un punto de entrada mínimo de FastAPI. La gestión de base de datos, health checks, manejo de errores y demás fundamentos del backend se incorporarán en las fases siguientes.

## Arquitectura prevista

La solución utilizará un monolito modular:

- Backend con Python, FastAPI, SQLAlchemy y PostgreSQL.
- Frontend con React, TypeScript y Vite.
- API REST versionada bajo `/api/v1`.
- Autenticación JWT y autorización por roles.
- Contenedores Docker y despliegue posterior en Azure.

## Estructura inicial

```text
.
├── backend/
│   ├── app/
│   │   └── main.py
│   ├── .env.example
│   └── requirements.txt
├── docs/
├── frontend/
├── infrastructure/
└── .github/
    └── workflows/
```

Los directorios todavía vacíos quedan preparados para las fases correspondientes. No contienen implementación anticipada.

## Requisitos locales

- Python 3.13
- Git

Node.js, PostgreSQL y Docker serán necesarios en fases posteriores.

## Preparación del backend en Windows PowerShell

Crear el entorno virtual:

```powershell
py -3.13 -m venv .venv
```

Activarlo:

```powershell
.\.venv\Scripts\Activate.ps1
```

Si PowerShell impide ejecutar el script de activación, se puede usar directamente el intérprete del entorno virtual en los comandos siguientes.

Instalar las dependencias:

```powershell
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
```

Iniciar la API desde la raíz del proyecto:

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.app.main:app --reload
```

La aplicación quedará disponible en `http://127.0.0.1:8000` y la documentación automática en `http://127.0.0.1:8000/docs`.

## Variables de entorno

`backend/.env.example` documenta las variables esperadas sin incluir credenciales reales. Para el desarrollo futuro se copiará como `.env`, archivo que Git ignora.

## Principios del proyecto

- Desarrollo por fases pequeñas y verificables.
- Separación entre rutas, lógica de negocio y acceso a datos.
- Datos completamente ficticios.
- Secretos fuera del código y del repositorio.
- Pruebas y documentación como parte de cada funcionalidad.

## Licencia

Este proyecto se distribuye bajo la licencia MIT.

