import { Card } from "@/components/ui/card";
import { cn } from "@/lib/utils";

interface RiskHeatmapProps {
    scores?: {
        overall: number;
        by_category: Record<string, number>;
    };
}

export function RiskHeatmap({ scores }: RiskHeatmapProps) {
    if (!scores || !scores.by_category) return <div className="text-sm text-muted-foreground">No risk data available.</div>;

    const categories = Object.entries(scores.by_category);

    const getColor = (score: number) => {
        if (score >= 80) return "bg-green-500/20 text-green-700 border-green-500/30";
        if (score >= 60) return "bg-yellow-500/20 text-yellow-700 border-yellow-500/30";
        if (score >= 40) return "bg-orange-500/20 text-orange-700 border-orange-500/30";
        return "bg-red-500/20 text-red-700 border-red-500/30";
    };

    return (
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 md:grid-cols-4">
            {categories.map(([cat, score]) => (
                <div
                    key={cat}
                    className={cn(
                        "flex flex-col items-center justify-center rounded-lg border p-3 text-center transition-all hover:scale-105",
                        getColor(score)
                    )}
                >
                    <span className="text-xs font-semibold uppercase tracking-wider opacity-80">
                        {cat.replace(/_/g, " ")}
                    </span>
                    <span className="text-xl font-bold">{score}</span>
                </div>
            ))}
        </div>
    );
}
