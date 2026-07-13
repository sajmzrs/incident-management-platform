from fastapi import FastAPI


app = FastAPI(
    title="Plataforma de Gestión de Incidentes TI",
    description="API para la gestión de incidentes tecnológicos.",
    version="0.1.0",
)


@app.get("/", tags=["General"])
def read_root() -> dict[str, str]:
    """Confirma que la aplicación FastAPI está disponible."""
    return {
        "application": "Plataforma de Gestión de Incidentes TI",
        "status": "running",
    }

