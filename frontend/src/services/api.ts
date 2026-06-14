import type { DiagnoseRequest, DiagnoseResponse, Symptom } from "../types";

const BASE_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

async function apiFetch<T>(path: string, init?: RequestInit): Promise<T> {
    const res = await fetch(`${BASE_URL}${path}`, {
        headers: { "Content-Type": "application/json" },
        ...init,
    });

    if (!res.ok) {
        const text = await res.text().catch(() => "Unknown error");
        throw new Error(`API ${res.status}: ${text}`);
    }

    return res.json() as Promise<T>;
}

export async function getSymptoms(): Promise<Symptom[]> {
    return apiFetch<Symptom[]>("/api/symptoms");
}

export async function diagnose(payload: DiagnoseRequest): Promise<DiagnoseResponse> {
    return apiFetch<DiagnoseResponse>("/api/diagnose", {
        method: "POST",
        body: JSON.stringify(payload),
    });
}