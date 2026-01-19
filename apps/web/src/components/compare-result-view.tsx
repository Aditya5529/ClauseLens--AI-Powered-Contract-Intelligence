import {
    Card,
    CardContent,
    CardDescription,
    CardHeader,
    CardTitle,
} from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { ScrollArea } from "@/components/ui/scroll-area";
import { ArrowRight, Minus, Plus, AlertTriangle } from "lucide-react";

interface CompareChange {
    change_type: "added" | "removed" | "modified";
    summary: string;
    clause_ref: { label: string; excerpt: string };
    severity_delta?: number | null;
}

interface CompareResult {
    summary: string;
    role: string;
    changed_obligations: CompareChange[];
    changed_risks: CompareChange[];
    added_clauses: string[];
    removed_clauses: string[];
}

export function CompareResultView({ result }: { result: CompareResult }) {
    if (!result) return null;

    return (
        <div className="space-y-6">
            <Card>
                <CardHeader>
                    <CardTitle>Comparison Result ({result.role})</CardTitle>
                    <CardDescription>{result.summary}</CardDescription>
                </CardHeader>
            </Card>

            <Tabs defaultValue="obligations" className="w-full">
                <TabsList className="grid w-full grid-cols-2">
                    <TabsTrigger value="obligations">Changed Obligations</TabsTrigger>
                    <TabsTrigger value="risks">Changed Risks</TabsTrigger>
                </TabsList>

                <TabsContent value="obligations" className="mt-4">
                    <ChangeList changes={result.changed_obligations} type="obligation" />
                </TabsContent>

                <TabsContent value="risks" className="mt-4">
                    <ChangeList changes={result.changed_risks} type="risk" />
                </TabsContent>
            </Tabs>

            <div className="grid gap-6 md:grid-cols-2">
                <Card>
                    <CardHeader>
                        <CardTitle className="text-green-600 flex items-center gap-2">
                            <Plus className="h-5 w-5" /> Added Clauses
                        </CardTitle>
                    </CardHeader>
                    <CardContent>
                        <ul className="list-disc pl-5 text-sm space-y-1">
                            {result.added_clauses.map((c, i) => <li key={i}>{c}</li>)}
                            {result.added_clauses.length === 0 && <li className="text-muted-foreground">None</li>}
                        </ul>
                    </CardContent>
                </Card>
                <Card>
                    <CardHeader>
                        <CardTitle className="text-red-600 flex items-center gap-2">
                            <Minus className="h-5 w-5" /> Removed Clauses
                        </CardTitle>
                    </CardHeader>
                    <CardContent>
                        <ul className="list-disc pl-5 text-sm space-y-1">
                            {result.removed_clauses.map((c, i) => <li key={i}>{c}</li>)}
                            {result.removed_clauses.length === 0 && <li className="text-muted-foreground">None</li>}
                        </ul>
                    </CardContent>
                </Card>
            </div>
        </div>
    );
}

function ChangeList({ changes, type }: { changes: CompareChange[], type: "obligation" | "risk" }) {
    if (!changes.length) {
        return <div className="p-4 text-center text-muted-foreground bg-muted/20 rounded-lg">No changes detected.</div>;
    }

    return (
        <div className="space-y-4">
            {changes.map((change, i) => (
                <Card key={i} className="border-l-4 border-l-primary">
                    <CardHeader className="pb-2">
                        <div className="flex items-center justify-between">
                            <Badge variant={
                                change.change_type === "added" ? "default" :
                                    change.change_type === "removed" ? "destructive" : "secondary"
                            }>
                                {change.change_type.toUpperCase()}
                            </Badge>
                            {change.severity_delta !== undefined && change.severity_delta !== null && change.severity_delta !== 0 && (
                                <Badge variant="outline" className={change.severity_delta > 0 ? "text-red-500 border-red-200" : "text-green-500 border-green-200"}>
                                    Severity {change.severity_delta > 0 ? "+" : ""}{change.severity_delta}
                                </Badge>
                            )}
                        </div>
                        <CardTitle className="text-base mt-2">{change.summary}</CardTitle>
                    </CardHeader>
                    <CardContent className="text-sm text-muted-foreground">
                        <div className="flex items-center gap-2">
                            <span>Clause: {change.clause_ref.label}</span>
                            <span className="italic opacity-70">"{change.clause_ref.excerpt}"</span>
                        </div>
                    </CardContent>
                </Card>
            ))}
        </div>
    )
}
