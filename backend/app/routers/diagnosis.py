"""
Router: Diagnosis API
Prefix: /api
Endpoints:
  GET  /api/symptoms  → Daftar semua gejala
  POST /api/diagnose  → Jalankan diagnosa berdasarkan gejala yang dipilih
  GET  /api/rules     → Daftar semua rule (untuk keperluan debug/referensi)
"""

from fastapi import APIRouter, HTTPException, status

from app.engine.forward_chaining import run_inference
from app.knowledge_base.rules import RULES
from app.knowledge_base.symptoms import SYMPTOMS
from app.schemas.diagnosis import (
    DiagnoseRequest,
    DiagnoseResponse,
    DiagnosisResultItem,
    SymptomItem,
)

router = APIRouter(prefix="/api", tags=["Diagnosis"])


@router.get(
    "/symptoms",
    response_model=list[SymptomItem],
    summary="Daftar Semua Gejala",
    description="Kembalikan semua 25 gejala (G01–G25) yang tersedia dalam sistem pakar.",
)
async def get_symptoms() -> list[SymptomItem]:
    """
    Endpoint untuk mengambil seluruh daftar gejala.
    Frontend menggunakan ini untuk menampilkan checklist.
    """
    return [
        SymptomItem(code=code, description=desc)
        for code, desc in sorted(SYMPTOMS.items())
    ]


@router.post(
    "/diagnose",
    response_model=DiagnoseResponse,
    summary="Diagnosa Kerusakan Motor",
    description=(
        "Jalankan inferensi Forward Chaining + Certainty Factor "
        "berdasarkan gejala yang dipilih pengguna. "
        "Kembalikan daftar kemungkinan diagnosa terurut dari CF tertinggi."
    ),
    responses={
        200: {"description": "Diagnosa berhasil dijalankan (meskipun tidak ada hasil)"},
        422: {"description": "Validasi input gagal"},
    },
)
async def diagnose(request: DiagnoseRequest) -> DiagnoseResponse:
    """
    Endpoint utama sistem pakar.

    Proses:
    1. Terima gejala yang dipilih beserta nilai CF per gejala
    2. Jalankan forward chaining untuk menemukan rule yang aktif
    3. Hitung CF gabungan (pakar × pengguna)
    4. Kembalikan hasil diagnosa terurut dari CF tertinggi
    """
    try:
        raw_results = run_inference(
            selected_symptoms=request.selected_symptoms,
            symptom_cf=request.symptom_cf,
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Inference engine error: {str(e)}",
        )

    results = [DiagnosisResultItem(**item) for item in raw_results]

    return DiagnoseResponse(
        has_match=len(results) > 0,
        results=results,
        total_results=len(results),
    )


@router.get(
    "/rules",
    summary="Daftar Semua Rule (Debug)",
    description="Kembalikan semua rule yang terdaftar di knowledge base. Berguna untuk debugging.",
)
async def get_rules() -> list[dict]:
    """
    Endpoint debug: tampilkan seluruh rule di knowledge base.
    """
    return [
        {
            "code": rule["code"],
            "conditions": rule["conditions"],
            "conclusion": rule["conclusion"],
            "cf_expert": rule["cf_expert"],
            "description": rule["description"],
        }
        for rule in RULES
    ]