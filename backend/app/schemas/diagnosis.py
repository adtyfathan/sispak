from pydantic import BaseModel, Field, field_validator

class DiagnoseRequest(BaseModel):
    """
    Request body untuk endpoint POST /api/diagnose.

    selected_symptoms: Daftar kode gejala yang dipilih pengguna (G01–G25).
    symptom_cf:        Nilai CF pengguna per gejala (0.0–1.0).
                       Gejala yang tidak ada di sini akan menggunakan CF=1.0.
    """

    selected_symptoms: list[str] = Field(
        ...,
        min_length=1,
        description="Daftar kode gejala yang dipilih, minimal 1 gejala",
        examples=[["G01", "G04", "G08", "G09", "G17"]],
    )
    symptom_cf: dict[str, float] = Field(
        default_factory=dict,
        description="Nilai CF pengguna per gejala (opsional, default 1.0 jika tidak diisi)",
        examples=[{"G01": 0.8, "G04": 0.6}],
    )

    @field_validator("selected_symptoms")
    @classmethod
    def validate_symptom_codes(cls, v: list[str]) -> list[str]:
        """Pastikan kode gejala dalam format yang benar (G01–G25)."""
        import re

        pattern = re.compile(r"^G\d{2}$")
        invalid = [code for code in v if not pattern.match(code.upper())]
        if invalid:
            raise ValueError(
                f"Kode gejala tidak valid: {invalid}. Format yang benar: G01–G25"
            )
        return [code.upper() for code in v]

    @field_validator("symptom_cf")
    @classmethod
    def validate_cf_values(cls, v: dict[str, float]) -> dict[str, float]:
        """Pastikan semua nilai CF berada di rentang 0.0–1.0."""
        invalid = {k: val for k, val in v.items() if not (0.0 <= val <= 1.0)}
        if invalid:
            raise ValueError(
                f"Nilai CF harus antara 0.0–1.0. Tidak valid: {invalid}"
            )
        return {k.upper(): val for k, val in v.items()}


class DiagnosisResultItem(BaseModel):
    """Satu item hasil diagnosa."""

    code: str = Field(description="Kode diagnosa (K01–K14)", examples=["K03"])
    name: str = Field(
        description="Nama kerusakan", examples=["Busi Lemah atau Mati"]
    )
    certainty_factor: float = Field(
        description="Nilai Certainty Factor akhir (0.0–1.0)", examples=[0.72]
    )
    confidence: str = Field(
        description="Label keyakinan dalam Bahasa Indonesia",
        examples=["Yakin"],
    )
    solution: str = Field(description="Rekomendasi penanganan awal")
    matched_symptoms: list[str] = Field(
        description="Kode gejala yang cocok dengan rule",
        examples=[["G01", "G04", "G08", "G09", "G17"]],
    )
    matched_rules: list[str] = Field(
        description="Kode rule yang aktif untuk diagnosa ini",
        examples=[["R03"]],
    )


class DiagnoseResponse(BaseModel):
    """Response dari endpoint POST /api/diagnose."""

    has_match: bool = Field(
        description="True jika ditemukan minimal satu diagnosa"
    )
    results: list[DiagnosisResultItem] = Field(
        description="Daftar hasil diagnosa, terurut dari CF tertinggi"
    )
    total_results: int = Field(
        description="Jumlah total diagnosa yang ditemukan"
    )


class SymptomItem(BaseModel):
    """Satu item gejala untuk endpoint GET /api/symptoms."""

    code: str = Field(description="Kode gejala", examples=["G01"])
    description: str = Field(
        description="Deskripsi gejala",
        examples=["Motor sulit dihidupkan / mesin susah hidup"],
    )