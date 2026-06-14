import { Activity, AlertCircle, ArrowLeft, RotateCcw } from "lucide-react";
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

import { DiagnosisResult } from "../components/DiagnosisResult";
import { SymptomChecklist } from "../components/SymptomChecklist";
import { Button } from "../components/ui/button";
import { diagnose, getSymptoms } from "../services/api";
import type { DiagnosisResult as DiagnosisResultType, Symptom } from "../types";

type Step = "input" | "loading" | "result" | "error";

export function DiagnosisPage() {
    const [symptoms, setSymptoms] = useState<Symptom[]>([]);
    const [step, setStep] = useState<Step>("input");
    const [results, setResults] = useState<DiagnosisResultType[]>([]);
    const [errorMsg, setErrorMsg] = useState<string>("");
    const [loadingSymptoms, setLoadingSymptoms] = useState(true);

    // Fetch daftar gejala saat pertama kali load
    useEffect(() => {
        async function fetchSymptoms() {
            try {
                const data = await getSymptoms();
                setSymptoms(data);
            } catch (err) {
                setErrorMsg("Gagal memuat daftar gejala. Pastikan backend berjalan di port 8000.");
                setStep("error");
            } finally {
                setLoadingSymptoms(false);
            }
        }
        void fetchSymptoms();
    }, []);

    async function handleDiagnose(selected: string[], cfMap: Record<string, number>) {
        setStep("loading");
        setResults([]);
        setErrorMsg("");

        try {
            const response = await diagnose({
                selected_symptoms: selected,
                symptom_cf: cfMap,
            });

            setResults(response.results);
            setStep("result");

            // Scroll to top untuk lihat hasil
            window.scrollTo({ top: 0, behavior: "smooth" });
        } catch (err) {
            const msg = err instanceof Error ? err.message : "Terjadi kesalahan tidak diketahui";
            setErrorMsg(msg);
            setStep("error");
        }
    }

    function reset() {
        setStep("input");
        setResults([]);
        setErrorMsg("");
    }

    return (
        <div className="min-h-screen bg-background text-foreground">
            {/* Header */}
            <header className="sticky top-0 z-10 border-b border-border bg-background/95 backdrop-blur-sm px-4 py-3 flex items-center gap-3">
                <Link
                    to="/"
                    className="text-muted-foreground hover:text-foreground transition-colors"
                    aria-label="Kembali ke beranda"
                >
                    <ArrowLeft className="h-5 w-5" />
                </Link>
                <div className="flex items-center gap-2">
                    <Activity className="h-4 w-4 text-primary" />
                    <span className="font-semibold text-sm">Diagnosa Motor</span>
                </div>
                {step === "result" && (
                    <Button
                        variant="ghost"
                        size="sm"
                        onClick={reset}
                        className="ml-auto text-muted-foreground hover:text-foreground gap-1.5 text-xs"
                    >
                        <RotateCcw className="h-3.5 w-3.5" />
                        Diagnosa Ulang
                    </Button>
                )}
            </header>

            <div className="max-w-2xl mx-auto px-4 py-6 pb-24">
                {/* Loading state gejala */}
                {loadingSymptoms && step !== "error" && (
                    <div className="flex flex-col items-center gap-3 py-20 text-center">
                        <div className="h-8 w-8 rounded-full border-2 border-primary border-t-transparent animate-spin" />
                        <p className="text-sm text-muted-foreground">Memuat daftar gejala...</p>
                    </div>
                )}

                {/* Error state */}
                {step === "error" && (
                    <div className="flex flex-col items-center gap-4 py-16 text-center">
                        <div className="rounded-full bg-red-500/10 p-4">
                            <AlertCircle className="h-8 w-8 text-red-400" />
                        </div>
                        <div>
                            <p className="font-semibold text-foreground">Terjadi Kesalahan</p>
                            <p className="text-sm text-muted-foreground mt-1 max-w-sm">{errorMsg}</p>
                        </div>
                        <Button
                            onClick={() => {
                                setStep("input");
                                setLoadingSymptoms(true);
                                getSymptoms()
                                    .then(setSymptoms)
                                    .catch(() => { })
                                    .finally(() => setLoadingSymptoms(false));
                            }}
                            variant="outline"
                            className="border-border gap-2"
                        >
                            <RotateCcw className="h-4 w-4" />
                            Coba Lagi
                        </Button>
                    </div>
                )}

                {/* Loading inferensi */}
                {step === "loading" && (
                    <div className="flex flex-col items-center gap-4 py-20 text-center">
                        <div className="relative">
                            <div className="h-16 w-16 rounded-full border-2 border-muted" />
                            <div className="absolute inset-0 h-16 w-16 rounded-full border-2 border-primary border-t-transparent animate-spin" />
                            <Activity className="absolute inset-0 m-auto h-6 w-6 text-primary" />
                        </div>
                        <div>
                            <p className="font-semibold text-foreground">Menjalankan inferensi...</p>
                            <p className="text-sm text-muted-foreground mt-1">
                                Mencocokkan gejala dengan knowledge base
                            </p>
                        </div>
                    </div>
                )}

                {/* Input step */}
                {step === "input" && !loadingSymptoms && symptoms.length > 0 && (
                    <div className="space-y-5">
                        <div>
                            <h2 className="text-lg font-bold text-foreground">Pilih Gejala</h2>
                            <p className="text-sm text-muted-foreground mt-1">
                                Centang semua gejala yang dialami motor, lalu atur tingkat keyakinan tiap gejala
                                menggunakan slider.
                            </p>
                        </div>
                        <SymptomChecklist
                            symptoms={symptoms}
                            onDiagnose={handleDiagnose}
                            // isLoading={step === "loading"}
                        />
                    </div>
                )}

                {/* Result step */}
                {step === "result" && (
                    <div className="space-y-5">
                        <div>
                            <h2 className="text-lg font-bold text-foreground">Hasil Diagnosa</h2>
                            <p className="text-sm text-muted-foreground mt-1">
                                Kerusakan diurutkan berdasarkan nilai Certainty Factor tertinggi.
                            </p>
                        </div>
                        <DiagnosisResult results={results} />

                        <div className="pt-4">
                            <Button
                                onClick={reset}
                                variant="outline"
                                className="w-full border-border gap-2 text-muted-foreground hover:text-foreground"
                            >
                                <RotateCcw className="h-4 w-4" />
                                Diagnosa Ulang dengan Gejala Berbeda
                            </Button>
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
}