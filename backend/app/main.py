import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.routers import diagnosis

# ── Konfigurasi dari environment variable ─────────────────────────────────────
CORS_ORIGINS_RAW = os.getenv("CORS_ORIGINS", "http://localhost:5173")
CORS_ORIGINS = [origin.strip() for origin in CORS_ORIGINS_RAW.split(",")]

# ── FastAPI App ────────────────────────────────────────────────────────────────
app = FastAPI(
    title="Sistem Pakar Diagnosa Kerusakan Motor Matic",
    description=(
        "REST API untuk sistem pakar diagnosa kerusakan motor matic "
        "menggunakan metode Forward Chaining + Certainty Factor. "
        "\n\n**Endpoint utama:**\n"
        "- `GET /api/symptoms` — Daftar semua gejala\n"
        "- `POST /api/diagnose` — Jalankan diagnosa\n"
        "- `GET /api/rules` — Lihat semua rule (debug)"
    ),
    version="1.0.0",
    contact={
        "name": "Sistem Pakar Motor Matic",
    },
)

# ── CORS Middleware ────────────────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)

# ── Routers ───────────────────────────────────────────────────────────────────
app.include_router(diagnosis.router)


# ── Health Check ──────────────────────────────────────────────────────────────
@app.get("/", tags=["Health"], summary="Health Check")
async def root() -> JSONResponse:
    """Health check endpoint."""
    return JSONResponse(
        content={
            "status": "ok",
            "service": "Sistem Pakar Motor Matic API",
            "version": "1.0.0",
            "docs": "/docs",
        }
    )


@app.get("/health", tags=["Health"], summary="Detailed Health Check")
async def health() -> JSONResponse:
    """Detailed health check dengan info knowledge base."""
    from app.knowledge_base.diagnoses import DIAGNOSES
    from app.knowledge_base.rules import RULES
    from app.knowledge_base.symptoms import SYMPTOMS

    return JSONResponse(
        content={
            "status": "ok",
            "knowledge_base": {
                "symptoms": len(SYMPTOMS),
                "diagnoses": len(DIAGNOSES),
                "rules": len(RULES),
            },
        }
    )