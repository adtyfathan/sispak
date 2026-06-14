export interface Symptom {
    code: string; // "G01" – "G25"
    description: string;
}

export interface DiagnosisResult {
    code: string; // "K01" – "K14"
    name: string;
    certainty_factor: number; // 0.0 – 1.0
    confidence: string; // "Sangat Yakin" | "Yakin" | "Cukup Yakin" | "Kurang Yakin"
    solution: string;
    matched_symptoms: string[];
    matched_rules: string[];
}

export interface DiagnoseRequest {
    selected_symptoms: string[];
    symptom_cf: Record<string, number>; // { "G01": 0.8, ... }
}

export interface DiagnoseResponse {
    results: DiagnosisResult[];
    has_match: boolean;
    total_results: number;
}