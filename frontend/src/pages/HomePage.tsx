import { Activity, BookOpen, Brain, ChevronRight, Wrench, Zap } from "lucide-react";
import { Link } from "react-router-dom";

import { Badge } from "../components/ui/badge";
import { Button } from "../components/ui/button";

const FEATURES = [
    {
        icon: Brain,
        title: "Forward Chaining",
        desc: "Mesin inferensi berbasis aturan yang mencocokkan gejala secara sistematis.",
    },
    {
        icon: Zap,
        title: "Certainty Factor",
        desc: "Nilai keyakinan dihitung dari pakar dan input pengguna secara bersamaan.",
    },
    {
        icon: Wrench,
        title: "Rekomendasi Penanganan",
        desc: "Setiap diagnosa dilengkapi langkah penanganan awal yang spesifik.",
    },
];

export function HomePage() {
    return (
        <div className="min-h-screen bg-background text-foreground flex flex-col">
            {/* Nav */}
            <header className="border-b border-border px-6 py-4 flex items-center justify-between">
                <div className="flex items-center gap-2">
                    <Activity className="h-5 w-5 text-primary" />
                    <span className="font-semibold text-sm tracking-tight">DiagMotor</span>
                </div>
                <Badge className="text-xs bg-primary/10 text-primary border-primary/20">
                    Sistem Pakar v1.0
                </Badge>
            </header>

            {/* Hero */}
            <main className="flex-1 flex flex-col items-center justify-center px-6 py-20 text-center max-w-2xl mx-auto w-full">
                {/* Icon hero */}
                <div className="mb-8 relative">
                    <div className="absolute inset-0 rounded-full bg-primary/20 blur-2xl scale-150" />
                    <div className="relative rounded-2xl bg-card border border-border p-5 inline-flex">
                        <Activity className="h-12 w-12 text-primary" strokeWidth={1.5} />
                    </div>
                </div>

                <h1 className="text-4xl font-bold tracking-tight mb-4 leading-tight">
                    Diagnosa Kerusakan
                    <br />
                    <span className="text-primary">Motor Matic</span>
                </h1>

                <p className="text-muted-foreground text-base leading-relaxed mb-3 max-w-md">
                    Sistem pakar berbasis Forward Chaining dan Certainty Factor untuk membantu
                    mengidentifikasi kerusakan motor matic dari gejala yang dialami.
                </p>

                <p className="text-muted-foreground/60 text-sm mb-10">
                    Pilih gejala yang sesuai, atur tingkat keyakinan, dan dapatkan diagnosis dalam hitungan
                    detik.
                </p>

                <div className="flex items-center gap-3 flex-wrap justify-center">
                    <Button
                        asChild
                        size="lg"
                        className="bg-primary text-primary-foreground hover:bg-primary/90 gap-2"
                    >
                        <Link to="/diagnosa">
                            Mulai Diagnosa
                            <ChevronRight className="h-4 w-4" />
                        </Link>
                    </Button>
                    <Button
                        asChild
                        variant="outline"
                        size="lg"
                        className="border-border text-foreground hover:bg-muted gap-2"
                    >
                        <a href="http://localhost:8000/docs" target="_blank" rel="noopener noreferrer">
                            <BookOpen className="h-4 w-4" />
                            API Docs
                        </a>
                    </Button>
                </div>
            </main>

            {/* Features */}
            <section className="border-t border-border px-6 py-12">
                <div className="max-w-3xl mx-auto grid grid-cols-1 sm:grid-cols-3 gap-6">
                    {FEATURES.map(({ icon: Icon, title, desc }) => (
                        <div key={title} className="flex flex-col gap-3">
                            <div className="w-8 h-8 rounded-lg bg-primary/10 flex items-center justify-center">
                                <Icon className="h-4 w-4 text-primary" />
                            </div>
                            <div>
                                <p className="font-semibold text-sm text-foreground">{title}</p>
                                <p className="text-xs text-muted-foreground leading-relaxed mt-1">{desc}</p>
                            </div>
                        </div>
                    ))}
                </div>
            </section>

            {/* Footer */}
            <footer className="border-t border-border px-6 py-4 text-center text-xs text-muted-foreground">
                Sistem Pakar Diagnosa Motor Matic — Metode Forward Chaining + Certainty Factor
            </footer>
        </div>
    );
}