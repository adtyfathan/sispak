"""
Forward Chaining Inference Engine
===================================
Proses inferensi sistem pakar menggunakan metode Forward Chaining
dikombinasikan dengan Certainty Factor.

Alur kerja:
  1. Terima daftar gejala yang dipilih pengguna beserta nilai CF per gejala
  2. Iterasi seluruh rule di knowledge base
  3. Cek apakah SEMUA kondisi IF terpenuhi oleh gejala yang dipilih
  4. Jika rule aktif: hitung CF gabungan (pakar × pengguna)
  5. Jika satu diagnosis muncul dari beberapa rule: kombinasikan CF secara paralel
  6. Urutkan hasil dari CF tertinggi ke terendah
"""

from app.engine.certainty_factor import (
    calculate_cf,
    calculate_user_cf_from_symptoms,
    combine_cf,
    get_confidence_label,
)
from app.knowledge_base.diagnoses import DIAGNOSES
from app.knowledge_base.rules import RULES


def run_inference(
    selected_symptoms: list[str],
    symptom_cf: dict[str, float] | None = None,
) -> list[dict]:
    """
    Jalankan inferensi forward chaining terhadap gejala yang dipilih pengguna.

    Args:
        selected_symptoms: Daftar kode gejala yang dipilih (e.g. ["G01", "G04"])
        symptom_cf:        Dict opsional {kode_gejala: nilai_cf_pengguna (0.0–1.0)}
                           Jika tidak disediakan, semua gejala terpilih diasumsikan CF=1.0

    Returns:
        List dict hasil diagnosa, terurut dari CF tertinggi:
        [
            {
                "code": "K03",
                "name": "Busi Lemah atau Mati",
                "certainty_factor": 0.72,
                "confidence": "Yakin",
                "solution": "...",
                "matched_symptoms": ["G01", "G04", "G08"],
                "matched_rules": ["R03"],
            },
            ...
        ]
    """
    if symptom_cf is None:
        symptom_cf = {}

    # Normalisasi: pastikan semua kode uppercase dan tidak ada spasi
    selected_set = {s.strip().upper() for s in selected_symptoms}

    # Dict untuk mengakumulasi CF per diagnosa (jika satu diagnosa muncul dari
    # beberapa rule yang aktif — jarang terjadi dengan dataset ini, tapi
    # diimplementasi untuk kebenaran algoritmik)
    diagnosis_cf_accumulator: dict[str, list[float]] = {}
    diagnosis_matched_symptoms: dict[str, set[str]] = {}
    diagnosis_matched_rules: dict[str, list[str]] = {}

    for rule in RULES:
        rule_conditions = [c.strip().upper() for c in rule["conditions"]]

        # Forward Chaining: semua kondisi IF harus terpenuhi
        if not all(cond in selected_set for cond in rule_conditions):
            continue

        # Rule aktif — hitung CF
        cf_user = calculate_user_cf_from_symptoms(
            conditions=rule_conditions,
            symptom_cf_map=symptom_cf,
            default_cf=1.0,
        )
        cf_result = calculate_cf(
            cf_expert=rule["cf_expert"],
            cf_user=cf_user,
        )

        conclusion = rule["conclusion"]

        # Akumulasi per diagnosa
        if conclusion not in diagnosis_cf_accumulator:
            diagnosis_cf_accumulator[conclusion] = []
            diagnosis_matched_symptoms[conclusion] = set()
            diagnosis_matched_rules[conclusion] = []

        diagnosis_cf_accumulator[conclusion].append(cf_result)
        diagnosis_matched_symptoms[conclusion].update(rule_conditions)
        diagnosis_matched_rules[conclusion].append(rule["code"])

    # Bangun hasil akhir
    results: list[dict] = []

    for diag_code, cf_list in diagnosis_cf_accumulator.items():
        # Kombinasi CF paralel jika satu diagnosa ditopang beberapa rule
        final_cf = combine_cf(cf_list)

        diag_info = DIAGNOSES.get(diag_code)
        if not diag_info:
            continue  # skip jika kode diagnosa tidak ada di knowledge base

        # Urutkan matched symptoms secara natural (G01, G02, ...)
        matched = sorted(diagnosis_matched_symptoms[diag_code])

        results.append(
            {
                "code": diag_code,
                "name": diag_info["name"],
                "certainty_factor": final_cf,
                "confidence": get_confidence_label(final_cf),
                "solution": diag_info["solution"],
                "matched_symptoms": matched,
                "matched_rules": diagnosis_matched_rules[diag_code],
            }
        )

    # Urutkan: CF tertinggi di atas; jika sama, urutkan berdasarkan kode K
    results.sort(key=lambda x: (-x["certainty_factor"], x["code"]))

    return results