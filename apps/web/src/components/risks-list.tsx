import {
    Card,
    CardContent,
    CardDescription,
    CardHeader,
    CardTitle,
} from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import {
    Accordion,
    AccordionContent,
    AccordionItem,
    AccordionTrigger,
} from "@/components/ui/accordion";
import { AlertCircle, AlertTriangle, ShieldAlert } from "lucide-react";

interface Risk {
    id: string;
    category: string;
    severity: "low" | "medium" | "high" | "critical";
    description: string;
    rationale: string;
    clause_ref: { label: string; excerpt: string };
    negotiation_suggestion?: string | null;
}

interface RisksListProps {
    risks?: Risk[];
    missing?: string[];
}

export function RisksList({ risks, missing }: RisksListProps) {
    const getSeverityIcon = (level: string) => {
        switch (level) {
            case "critical": return <ShieldAlert className="h-4 w-4 text-red-600" />;
            case "high": return <AlertTriangle className="h-4 w-4 text-orange-600" />;
            default: return <AlertCircle className="h-4 w-4 text-yellow-600" />;
        }
    };

    const getSeverityColor = (level: string) => {
        switch (level) {
            case "critical": return "destructive";
            case "high": return "default"; // or orange custom
            case "medium": return "secondary";
            default: return "outline";
        }
    };

    return (
        <div className="space-y-6">
            {/* Risks */}
            <div className="space-y-4">
                <h3 className="text-lg font-semibold">Identified Risks ({risks?.length || 0})</h3>
                <Accordion type="single" collapsible className="w-full">
                    {risks?.map((risk) => (
                        <AccordionItem key={risk.id} value={risk.id}>
                            <AccordionTrigger className="hover:no-underline">
                                <div className="flex items-center gap-3 text-left">
                                    {getSeverityIcon(risk.severity)}
                                    <span className="font-medium">{risk.category.toUpperCase()}</span>
                                    <Badge variant={getSeverityColor(risk.severity) as any}>
                                        {risk.severity}
                                    </Badge>
                                    <span className="text-sm text-muted-foreground font-normal line-clamp-1">
                                        {risk.description}
                                    </span>
                                </div>
                            </AccordionTrigger>
                            <AccordionContent className="space-y-4 px-4 pb-4">
                                <div className="grid gap-2 text-sm">
                                    <div className="font-semibold">Rationale:</div>
                                    <p className="text-muted-foreground">{risk.rationale}</p>

                                    {risk.negotiation_suggestion && (
                                        <div className="mt-2 rounded-md bg-muted p-2">
                                            <span className="font-semibold text-primary">Suggestion: </span>
                                            {risk.negotiation_suggestion}
                                        </div>
                                    )}

                                    <div className="mt-2 flex items-center gap-2 text-xs text-muted-foreground">
                                        <span>Clause: {risk.clause_ref.label}</span>
                                        <span className="italic">"{risk.clause_ref.excerpt}"</span>
                                    </div>
                                </div>
                            </AccordionContent>
                        </AccordionItem>
                    ))}
                </Accordion>
            </div>

            {/* Missing Clauses */}
            {missing && missing.length > 0 && (
                <Card className="border-yellow-500/50 bg-yellow-500/5">
                    <CardHeader>
                        <CardTitle className="text-yellow-700">Missing Clauses Detected</CardTitle>
                        <CardDescription>Major categories that appear to be absent.</CardDescription>
                    </CardHeader>
                    <CardContent className="flex flex-wrap gap-2">
                        {missing.map((cat) => (
                            <Badge key={cat} variant="outline" className="border-yellow-600 text-yellow-700">
                                Missing: {cat.replace(/_/g, " ")}
                            </Badge>
                        ))}
                    </CardContent>
                </Card>
            )}
        </div>
    );
}
