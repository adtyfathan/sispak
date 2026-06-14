import { Activity, Search, X } from "lucide-react";
import { useState } from "react";

import { Badge } from "../components/ui/badge";
import { Button } from "../components/ui/button";
import { Checkbox } from "../components/ui/checkbox";
import { Label } from "../components/ui/label";
import { Slider } from "../components/ui/slider";
import { cn } from "../../lib/utils";
import type { Symptom } from "../types";

interface SymptomChecklistProps {
    symptoms: Symptom[];
    onDiagnose: (selected: string[], cfMap: Record<string, number>) => void;
    isLoading?: boolean;
}

const CF_LABELS: { min: number; max: number; label: string; color: string }[] = [
    { min: 0.8, max: 1.0, label: "Sangat Yakin", color: "text-primary" },
    { min: 0.6, max: 0.79, label: "Yakin", color: "text-blue-400" },
    { min: 0.4, max: 0.59, label: "Cukup Yakin", color: "text-yellow-400" },
    { min: 0.0, max: 0.39, label: "Kurang Yakin", color: "text-muted-foreground" },
];

function getCFLabel(value: number) {
    return (
        CF_LABELS.find((l) => value >= l.min && value <= l.max) ?? CF_LABELS[CF_LABELS.length - 1]
    );
}

export function SymptomChecklist({ symptoms, onDiagnose, isLoading }: SymptomChecklistProps) {
    const [selected, setSelected] = useState<Set<string>>(new Set());
    const [cfMap, setCfMap] = useState<Record<string, number>>({});
    const [search, setSearch] = useState("");

    const filtered = symptoms.filter(
        (s) =>
            s.description.toLowerCase().includes(search.toLowerCase()) ||
            s.code.toLowerCase().includes(search.toLowerCase()),
    );

    function toggle(code: string) {
        setSelected((prev) => {
            const next = new Set(prev);
            if (next.has(code)) {
                next.delete(code);
                // Hapus CF saat unchecked
                setCfMap((m) => {
                    const updated = { ...m };
                    delete updated[code];
                    return updated;
                });
            } else {
                next.add(code);
                // Default CF = 1.0 saat pertama dicentang
                setCfMap((m) => ({ ...m, [code]: 1.0 }));
            }
            return next;
        });
    }

    function setCF(code: string, value: number) {
        setCfMap((m) => ({ ...m, [code]: value }));
    }

    function clearAll() {
        setSelected(new Set());
        setCfMap({});
    }

    function handleDiagnose() {
        onDiagnose(Array.from(selected), cfMap);
    }

    const selectedCount = selected.size;

    return (
        <div className="flex flex-col gap-5">
            {/* Search bar */}
            <div className="relative">
                <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground pointer-events-none" />
                <input
                    type="text"
                    placeholder="Cari gejala..."
                    value={search}
                    onChange={(e) => setSearch(e.target.value)}
                    className={cn(
                        "w-full rounded-lg border border-border bg-muted/50 py-2.5 pl-9 pr-4",
                        "text-sm text-foreground placeholder:text-muted-foreground",
                        "focus:outline-none focus:ring-2 focus:ring-ring focus:border-transparent",
                        "transition-all",
                    )}
                />
                {search && (
                    <button
                        onClick={() => setSearch("")}
                        className="absolute right-3 top-1/2 -translate-y-1/2 text-muted-foreground hover:text-foreground transition-colors"
                    >
                        <X className="h-3.5 w-3.5" />
                    </button>
                )}
            </div>

            {/* Gejala list */}
            <div className="space-y-1.5">
                {filtered.length === 0 ? (
                    <p className="text-sm text-muted-foreground text-center py-8">
                        Tidak ada gejala yang cocok dengan "{search}"
                    </p>
                ) : (
                    filtered.map((symptom) => {
                        const isChecked = selected.has(symptom.code);
                        const cfValue = cfMap[symptom.code] ?? 1.0;
                        const cfLabel = getCFLabel(cfValue);

                        return (
                            <div
                                key={symptom.code}
                                className={cn(
                                    "rounded-lg border transition-all duration-200",
                                    isChecked
                                        ? "border-primary/30 bg-primary/5"
                                        : "border-transparent bg-muted/30 hover:bg-muted/60",
                                )}
                            >
                                {/* Checkbox row */}
                                <div
                                    className="flex items-start gap-3 p-3 cursor-pointer"
                                    onClick={() => toggle(symptom.code)}
                                >
                                    <Checkbox
                                        id={symptom.code}
                                        checked={isChecked}
                                        onCheckedChange={() => toggle(symptom.code)}
                                        onClick={(e) => e.stopPropagation()}
                                        className="mt-0.5 border-border data-[state=checked]:bg-primary data-[state=checked]:border-primary"
                                    />
                                    <div className="flex-1 min-w-0">
                                        <Label
                                            htmlFor={symptom.code}
                                            className="cursor-pointer flex items-start gap-2"
                                            onClick={(e) => e.stopPropagation()}
                                        >
                                            <span className="shrink-0 text-xs font-mono text-muted-foreground mt-0.5">
                                                {symptom.code}
                                            </span>
                                            <span className="text-sm text-foreground leading-snug">
                                                {symptom.description}
                                            </span>
                                        </Label>
                                    </div>
                                </div>

                                {/* Slider CF — hanya muncul jika dicentang */}
                                {isChecked && (
                                    <div
                                        className="px-3 pb-3 pt-0 space-y-2"
                                        onClick={(e) => e.stopPropagation()}
                                    >
                                        <div className="flex items-center justify-between">
                                            <span className="text-xs text-muted-foreground">Tingkat keyakinan gejala</span>
                                            <span className={cn("text-xs font-medium", cfLabel.color)}>
                                                {cfLabel.label} ({cfValue.toFixed(1)})
                                            </span>
                                        </div>
                                        <Slider
                                            min={0}
                                            max={1}
                                            step={0.1}
                                            value={[cfValue]}
                                            onValueChange={([v]) => setCF(symptom.code, v)}
                                            className="w-full"
                                        />
                                        <div className="flex justify-between text-[10px] text-muted-foreground/60">
                                            <span>Tidak yakin</span>
                                            <span>Sangat yakin</span>
                                        </div>
                                    </div>
                                )}
                            </div>
                        );
                    })
                )}
            </div>

            {/* Footer: selected count + actions */}
            <div className="sticky bottom-0 bg-background/95 backdrop-blur-sm pt-3 pb-1 border-t border-border mt-2">
                <div className="flex items-center justify-between gap-3">
                    <div className="flex items-center gap-2">
                        <Badge
                            className={cn(
                                "text-xs",
                                selectedCount > 0
                                    ? "bg-primary/20 text-primary border-primary/30"
                                    : "bg-muted text-muted-foreground border-border",
                            )}
                        >
                            {selectedCount} gejala dipilih
                        </Badge>
                        {selectedCount > 0 && (
                            <button
                                onClick={clearAll}
                                className="text-xs text-muted-foreground hover:text-foreground transition-colors underline underline-offset-2"
                            >
                                Hapus semua
                            </button>
                        )}
                    </div>

                    <Button
                        onClick={handleDiagnose}
                        disabled={selectedCount === 0 || isLoading}
                        className={cn(
                            "bg-primary text-primary-foreground hover:bg-primary/90",
                            "disabled:opacity-40 disabled:cursor-not-allowed",
                            "flex items-center gap-2",
                        )}
                    >
                        <Activity className="h-4 w-4" />
                        {isLoading ? "Mendiagnosa..." : "Diagnosa"}
                    </Button>
                </div>
            </div>
        </div>
    );
}