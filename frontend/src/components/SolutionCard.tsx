import { Wrench } from "lucide-react";

import { Card, CardContent, CardHeader, CardTitle } from "../components/ui/card";

interface SolutionCardProps {
    solution: string;
}

export function SolutionCard({ solution }: SolutionCardProps) {
    return (
        <Card className="bg-primary/5 border-primary/20">
            <CardHeader className="pb-2 pt-4 px-4">
                <CardTitle className="flex items-center gap-2 text-sm font-semibold text-primary">
                    <Wrench className="h-4 w-4 shrink-0" />
                    Rekomendasi Penanganan
                </CardTitle>
            </CardHeader>
            <CardContent className="px-4 pb-4">
                <p className="text-sm text-foreground/80 leading-relaxed">{solution}</p>
            </CardContent>
        </Card>
    );
}