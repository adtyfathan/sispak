"""
Knowledge Base: Basis Aturan Forward Chaining (R01–R14)

Penentuan CF Expert berdasarkan jumlah kondisi dan spesifisitas gejala:
  - 6 kondisi spesifik  → cf_expert = 0.90
  - 5 kondisi           → cf_expert = 0.85
  - 4 kondisi           → cf_expert = 0.80
  - 3 kondisi           → cf_expert = 0.75
  - 2 kondisi           → cf_expert = 0.70

Catatan: R05 (Kampas Ganda) mendapat cf_expert = 0.75 meski hanya 2 kondisi
karena kombinasi G06+G15 sangat spesifik dan khas untuk kerusakan ini.
"""

from typing import TypedDict


class Rule(TypedDict):
    code: str
    conditions: list[str]
    conclusion: str       # kode diagnosa K01–K14
    cf_expert: float      # nilai keyakinan pakar (0.0–1.0)
    description: str      # deskripsi human-readable rule ini


RULES: list[Rule] = [
    {
        "code": "R01",
        "conditions": ["G05", "G07", "G11", "G15", "G19", "G20"],
        "conclusion": "K01",
        "cf_expert": 0.90,
        "description": (
            "Jika akselerasi berat, suara decit CVT, tenaga berkurang, "
            "tarikan selip, suara kasar digas, dan kecepatan puncak turun "
            "→ V-belt Aus atau Retak"
        ),
    },
    {
        "code": "R02",
        "conditions": ["G05", "G10", "G11", "G18", "G20"],
        "conclusion": "K02",
        "cf_expert": 0.85,
        "description": (
            "Jika akselerasi berat, suara klotok-klotok CVT, tenaga berkurang, "
            "akselerasi lambat, dan kecepatan puncak turun "
            "→ Roller CVT Peyang atau Aus"
        ),
    },
    {
        "code": "R03",
        "conditions": ["G01", "G04", "G08", "G09", "G17"],
        "conclusion": "K03",
        "cf_expert": 0.85,
        "description": (
            "Jika motor sulit hidup, mesin brebet, sering mati mendadak, "
            "bahan bakar boros, dan RPM tidak stabil "
            "→ Busi Lemah atau Mati"
        ),
    },
    {
        "code": "R04",
        "conditions": ["G01", "G02", "G03", "G12", "G14"],
        "conclusion": "K04",
        "cf_expert": 0.85,
        "description": (
            "Jika motor sulit hidup, suara cetek-cetek saat starter, "
            "lampu redup/mati, electric starter tidak respon, "
            "dan hanya bisa hidup dengan kick starter "
            "→ Aki Lemah atau Soak"
        ),
    },
    {
        "code": "R05",
        "conditions": ["G06", "G15"],
        "conclusion": "K05",
        "cf_expert": 0.75,
        "description": (
            "Jika ada getaran (gredek) saat gas awal dan tarikan selip "
            "saat akselerasi menengah "
            "→ Kampas Ganda Habis"
        ),
    },
    {
        "code": "R06",
        "conditions": ["G04", "G08", "G09", "G13", "G16", "G17"],
        "conclusion": "K06",
        "cf_expert": 0.90,
        "description": (
            "Jika mesin brebet, sering mati mendadak, BBM boros, "
            "bau bensin dari knalpot, MIL menyala, dan RPM tidak stabil "
            "→ Injektor Kotor atau Tersumbat"
        ),
    },
    {
        "code": "R07",
        "conditions": ["G21", "G22"],
        "conclusion": "K07",
        "cf_expert": 0.70,
        "description": (
            "Jika tarikan mesin terasa berat dan keluar asap putih dari knalpot "
            "→ Filter Udara Tersumbat"
        ),
    },
    {
        "code": "R08",
        "conditions": ["G22", "G24"],
        "conclusion": "K08",
        "cf_expert": 0.75,
        "description": (
            "Jika keluar asap putih dari knalpot dan lampu indikator injeksi "
            "(MIL) menyala "
            "→ Sensor Suhu Mesin (ECT) Rusak"
        ),
    },
    {
        "code": "R09",
        "conditions": ["G16", "G23", "G24"],
        "conclusion": "K09",
        "cf_expert": 0.75,
        "description": (
            "Jika MIL menyala, mesin brebet di kecepatan rendah, "
            "dan lampu indikator injeksi aktif "
            "→ ECU Mengalami Gangguan"
        ),
    },
    {
        "code": "R10",
        "conditions": ["G01", "G09", "G25"],
        "conclusion": "K10",
        "cf_expert": 0.75,
        "description": (
            "Jika motor sulit hidup, konsumsi BBM boros, "
            "dan mesin berisik/suara kasar abnormal "
            "→ Karburator Vakum Bermasalah"
        ),
    },
    {
        "code": "R11",
        "conditions": ["G05", "G10", "G25"],
        "conclusion": "K11",
        "cf_expert": 0.75,
        "description": (
            "Jika akselerasi berat, suara klotok-klotok CVT, "
            "dan mesin berisik/suara kasar abnormal "
            "→ Blok CVT Bermasalah"
        ),
    },
    {
        "code": "R12",
        "conditions": ["G01", "G04", "G17", "G23"],
        "conclusion": "K12",
        "cf_expert": 0.80,
        "description": (
            "Jika motor sulit hidup, mesin brebet digas, "
            "RPM tidak stabil, dan brebet di kecepatan rendah "
            "→ CDI Rusak atau Lemah"
        ),
    },
    {
        "code": "R13",
        "conditions": ["G03", "G12", "G14"],
        "conclusion": "K13",
        "cf_expert": 0.75,
        "description": (
            "Jika lampu redup/mati, electric starter tidak respon, "
            "dan motor hanya bisa hidup dengan kick starter "
            "→ Regulator Rectifier (Kiprok) Rusak"
        ),
    },
    {
        "code": "R14",
        "conditions": ["G03", "G12"],
        "conclusion": "K14",
        "cf_expert": 0.70,
        "description": (
            "Jika lampu indikator/speedometer redup atau mati "
            "dan electric starter tidak merespon sama sekali "
            "→ Sekering (Secker) Putus"
        ),
    },
]

# Index cepat: conclusion → rule (untuk lookup)
RULES_BY_CONCLUSION: dict[str, Rule] = {r["conclusion"]: r for r in RULES}