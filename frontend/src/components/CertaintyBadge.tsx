import { Badge } from "../components/ui/badge";
import { cn } from "../../lib/utils";

interface CertaintyBadgeProps {
    cf: number;
    label: string;
    className?: string;
}

function getBadgeStyle(cf: number): string {
    if (cf >= 0.8) {
        return "bg-primary/20 text-primary border border-primary/40";
    } else if (cf >= 0.6) {
        return "bg-blue-500/20 text-blue-400 border border-blue-500/40";
    } else if (cf >= 0.4) {
        return "bg-yellow-500/20 text-yellow-400 border border-yellow-500/40";
    } else {
        return "bg-muted text-muted-foreground border border-border";
    }
}

export function CertaintyBadge({ cf, label, className }: CertaintyBadgeProps) {
    return (
        <Badge
            className={cn(
                "text-xs font-medium px-2 py-0.5 rounded-md",
                getBadgeStyle(cf),
                className,
            )}
        >
            {label}
        </Badge>
    );
}