"use client";

import useSWR from "swr";
import { useParams } from "next/navigation";
import Link from "next/link";
import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Loader2, AlertTriangle, CheckCircle, FileText, ArrowLeft, Download } from "lucide-react";
import { RiskHeatmap } from "@/components/risk-heatmap"; // To be created
import { ObligationsList } from "@/components/obligations-list"; // To be created
import { RisksList } from "@/components/risks-list"; // To be created

const fetcher = (url: string) => fetch(url).then((res) => {
    if (!res.ok) throw new Error("Failed to fetch analysis");
    return res.json();
});

export default function DashboardPage() {
    const params = useParams();
    const id = params.id as string;
    const { data, error, isLoading } = useSWR(`/api/analysis/${id}`, fetcher, {
        refreshInterval: 1000, // Poll for updates if analysis is async?
        // Actually, our API is sync for now (await agent), but dashboard might load before? 
        // Wait, the /analyze POST returns the result immediately. 
        // So if we navigate here after POST, it should be ready.
        // If we support async background processing later, polling is good.
        // For now, retry on error is enough.
        shouldRetryOnError: true,
    });

    if (isLoading) {
        return (
            <div className="flex h-screen w-full flex-col items-center justify-center gap-4">
                <Loader2 className="h-8 w-8 animate-spin text-primary" />
                <p className="text-muted-foreground">Loading analysis results...</p>
            </div>
        );
    }

    if (error) {
        return (
            <div className="flex h-screen w-full flex-col items-center justify-center gap-4">
                <AlertTriangle className="h-8 w-8 text-destructive" />
                <p className="text-destructive font-medium">Error loading analysis</p>
                <Button asChild variant="outline">
                    <Link href="/analyze">Try Again</Link>
                </Button>
            </div>
        );
    }

    return (
        <div className="min-h-screen bg-muted/30 p-4 sm:p-6 lg:p-8">
            <div className="mx-auto max-w-7xl space-y-8">
                {/* Header */}
                <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
                    <div className="flex items-center gap-4">
                        <Button variant="ghost" size="icon" asChild>
                            <Link href="/analyze">
                                <ArrowLeft className="h-4 w-4" />
                            </Link>
                        </Button>
                        <div>
                            <h1 className="text-2xl font-bold tracking-tight">Contract Analysis</h1>
                            <p className="text-sm text-muted-foreground">ID: {id}</p>
                        </div>
                    </div>
                    <div className="flex gap-2">
                        <Button variant="outline" size="sm">
                            <Download className="mr-2 h-4 w-4" /> Export Report
                        </Button>
                        <Button variant="outline" size="sm">
                            <Download className="mr-2 h-4 w-4" /> Export ICS
                        </Button>
                    </div>
                </div>

                {/* Main Content */}
                <Tabs defaultValue="overview" className="space-y-6">
                    <TabsList className="grid w-full grid-cols-2 lg:w-[600px] lg:grid-cols-5">
                        <TabsTrigger value="overview">Overview</TabsTrigger>
                        <TabsTrigger value="obligations">Obligations</TabsTrigger>
                        <TabsTrigger value="risks">Risks</TabsTrigger>
                        <TabsTrigger value="negotiation">Negotiation</TabsTrigger>
                        <TabsTrigger value="exports" className="lg:hidden">Exports</TabsTrigger>
                    </TabsList>

                    <TabsContent value="overview" className="space-y-6">
                        <div className="grid gap-6 md:grid-cols-2">
                            <Card>
                                <CardHeader>
                                    <CardTitle>Analysis Summary</CardTitle>
                                </CardHeader>
                                <CardContent>
                                    <p className="text-sm leading-relaxed text-muted-foreground">
                                        {data.summary || "No summary available."}
                                    </p>
                                </CardContent>
                            </Card>

                            <Card>
                                <CardHeader>
                                    <CardTitle>Risk Heatmap</CardTitle>
                                    <CardDescription>Overall Score: {data.scores?.overall ?? "N/A"}/100</CardDescription>
                                </CardHeader>
                                <CardContent>
                                    <RiskHeatmap scores={data.scores} />
                                </CardContent>
                            </Card>
                        </div>
                    </TabsContent>

                    <TabsContent value="obligations">
                        <ObligationsList obligations={data.obligations} />
                    </TabsContent>

                    <TabsContent value="risks">
                        <RisksList risks={data.risks} missing={data.missing_clauses} />
                    </TabsContent>

                    <TabsContent value="negotiation">
                        <Card>
                            <CardHeader>
                                <CardTitle>Negotiation Strategy</CardTitle>
                                <CardDescription>Proposed points and email draft.</CardDescription>
                            </CardHeader>
                            <CardContent>
                                <p className="text-muted-foreground">Coming in Milestone 8...</p>
                            </CardContent>
                        </Card>
                    </TabsContent>
                </Tabs>
            </div>
        </div>
    );
}
