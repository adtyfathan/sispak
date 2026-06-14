import { AlertTriangle, CheckCircle2, Tag } from "lucide-react";

import { CertaintyBadge } from "../components/CertaintyBadge";
import { SolutionCard } from "../components/SolutionCard";
import { Badge } from "../components/ui/badge";
import { Card, CardContent, CardHeader } from "../components/ui/card";
import { Separator } from "../components/ui/separator";
import type { DiagnosisResult as DiagnosisResultType } from "../types";

interface DiagnosisResultProps {
    results: DiagnosisResultType[];
}

function CFBar({ value }: { value: number }) {
    const pct = Math.round(value * 100);
    return (
        <div className="flex items-center gap-3">
            <div className="flex-1 h-1.5 bg-muted rounded-full overflow-hidden">
                <div
                    className="h-full bg-primary rounded-full transition-all duration-500"
                    style={{ width: `${pct}%` }}
                />
            </div>
            <span className="text-xs font-mono text-muted-foreground w-10 text-right">
                {value.toFixed(2)}
            </span>
        </div>
    );
}

export function DiagnosisResult({ results }: DiagnosisResultProps) {
    if (results.length === 0) {
        return (
            <div className="flex flex-col items-center gap-4 py-16 text-center">
                <div className="rounded-full bg-muted p-4">
                    <AlertTriangle className="h-8 w-8 text-muted-foreground" />
                </div>
                <div>
                    <p className="font-semibold text-foreground">Tidak ada diagnosa ditemukan</p>
                    <p className="text-sm text-muted-foreground mt-1">
                        Gejala yang dipilih tidak cocok dengan rule manapun. Coba pilih gejala yang lebih
                        spesifik.
                    </p>
                </div>
            </div>
        );
    }

    return (
        <div className="space-y-4">
            <div className="flex items-center gap-2 text-sm text-muted-foreground">
                <CheckCircle2 className="h-4 w-4 text-primary" />
                <span>
                    Ditemukan <span className="text-foreground font-medium">{results.length}</span> kemungkinan
                    kerusakan
                </span>
            </div>

            {results.map((result, idx) => (
                <Card key={result.code} className="bg-card border-border overflow-hidden">
                    {/* Header rank indicator */}
                    <div
                        className={`h-0.5 w-full ${idx === 0 ? "bg-primary" : "bg-border"}`}
                        aria-hidden="true"
                    />

                    <CardHeader className="px-5 pt-5 pb-3">
                        <div className="flex items-start justify-between gap-3">
                            <div className="flex items-start gap-3 min-w-0">
                                {/* Rank badge */}
                                <span className="shrink-0 mt-0.5 flex h-6 w-6 items-center justify-center rounded-full bg-muted text-xs font-bold text-muted-foreground">
                                    {idx + 1}
                                </span>
                                <div className="min-w-0">
                                    <h3 className="font-semibold text-foreground leading-snug">{result.name}</h3>
                                    <div className="flex items-center gap-2 mt-1.5 flex-wrap">
                                        <span className="text-xs text-muted-foreground font-mono">{result.code}</span>
                                        <CertaintyBadge cf={result.certainty_factor} label={result.confidence} />
                                    </div>
                                </div>
                            </div>
                        </div>

                        {/* CF progress bar */}
                        <div className="mt-3">
                            <div className="flex justify-between items-center mb-1.5">
                                <span className="text-xs text-muted-foreground">Tingkat Keyakinan</span>
                            </div>
                            <CFBar value={result.certainty_factor} />
                        </div>
                    </CardHeader>

                    <CardContent className="px-5 pb-5 space-y-4">
                        <Separator className="bg-border" />

                        {/* Matched symptoms */}
                        <div>
                            <p className="text-xs text-muted-foreground mb-2 flex items-center gap-1.5">
                                <Tag className="h-3.5 w-3.5" />
                                Gejala yang cocok ({result.matched_symptoms.length})
                            </p>
                            <div className="flex flex-wrap gap-1.5">
                                {result.matched_symptoms.map((sym) => (
                                    <Badge
                                        key={sym}
                                        className="text-xs font-mono bg-muted text-muted-foreground border-border px-2 py-0.5"
                                    >
                                        {sym}
                                    </Badge>
                                ))}
                            </div>
                        </div>

                        {/* Solution */}
                        <SolutionCard solution={result.solution} />
                    </CardContent>
                </Card>
            ))}
        </div>
    );
}