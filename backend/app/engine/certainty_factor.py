"""
Certainty Factor (CF) Calculator
=================================
Implementasi metode Certainty Factor untuk sistem pakar.

Formula:
  CF(H, E) = CF_pakar × CF_pengguna

  Kombinasi paralel (beberapa evidence mendukung hipotesis sama):
  CF_combined(CF1, CF2) = CF1 + CF2 × (1 - CF1)

Catatan:
  - CF_pengguna adalah rata-rata CF dari semua gejala yang terpenuhi dalam
    sebuah rule. Ini adalah konvensi umum untuk forward chaining multi-premis.
  - Nilai CF akhir dibulatkan ke 4 desimal untuk konsistensi output.
"""


def calculate_cf(cf_expert: float, cf_user: float) -> float:
    """
    Hitung CF untuk satu rule berdasarkan nilai pakar dan pengguna.

    Args:
        cf_expert: Keyakinan pakar terhadap rule (0.0–1.0)
        cf_user:   Keyakinan pengguna terhadap evidence (0.0–1.0)

    Returns:
        Nilai CF gabungan (0.0–1.0)
    """
    if not (0.0 <= cf_expert <= 1.0):
        raise ValueError(f"cf_expert harus antara 0.0–1.0, diterima: {cf_expert}")
    if not (0.0 <= cf_user <= 1.0):
        raise ValueError(f"cf_user harus antara 0.0–1.0, diterima: {cf_user}")

    result = cf_expert * cf_user
    return round(result, 4)


def combine_cf(cf_list: list[float]) -> float:
    """
    Kombinasikan beberapa nilai CF yang mendukung hipotesis yang sama
    menggunakan formula CF paralel secara iteratif.

    Formula per iterasi: CF_combined = CF_old + CF_new × (1 - CF_old)

    Args:
        cf_list: List nilai CF yang akan dikombinasikan (semua 0.0–1.0)

    Returns:
        Nilai CF final yang dikombinasikan (0.0–1.0)
    """
    if not cf_list:
        return 0.0
    if len(cf_list) == 1:
        return round(cf_list[0], 4)

    # Filter nilai nol — tidak perlu dikombinasikan
    valid = [cf for cf in cf_list if cf > 0.0]
    if not valid:
        return 0.0

    combined = valid[0]
    for cf_new in valid[1:]:
        combined = combined + cf_new * (1 - combined)

    return round(combined, 4)


def get_confidence_label(cf: float) -> str:
    """
    Konversi nilai CF numerik ke label keyakinan dalam Bahasa Indonesia.

    Args:
        cf: Nilai certainty factor (0.0–1.0)

    Returns:
        Label keyakinan: "Sangat Yakin" | "Yakin" | "Cukup Yakin" | "Kurang Yakin"
    """
    if cf >= 0.8:
        return "Sangat Yakin"
    elif cf >= 0.6:
        return "Yakin"
    elif cf >= 0.4:
        return "Cukup Yakin"
    else:
        return "Kurang Yakin"


def calculate_user_cf_from_symptoms(
    conditions: list[str],
    symptom_cf_map: dict[str, float],
    default_cf: float = 1.0,
) -> float:
    """
    Hitung CF pengguna untuk sebuah rule berdasarkan rata-rata CF
    dari semua gejala yang menjadi kondisi rule tersebut.

    Untuk gejala yang dicentang tapi tidak ada nilai CF eksplisit,
    gunakan default_cf (default 1.0 = pengguna sangat yakin).

    Args:
        conditions:     Daftar kode gejala yang menjadi kondisi rule
        symptom_cf_map: Dict {kode_gejala: nilai_cf_dari_pengguna}
        default_cf:     Nilai CF fallback jika gejala tidak ada di map

    Returns:
        Rata-rata CF pengguna dari semua kondisi (0.0–1.0)
    """
    if not conditions:
        return 0.0

    total = sum(symptom_cf_map.get(g, default_cf) for g in conditions)
    average = total / len(conditions)
    return round(average, 4)