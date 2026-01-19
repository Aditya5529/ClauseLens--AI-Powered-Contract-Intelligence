"use client";

import { X, FileText, ShieldAlert, BadgeDollarSign, CheckCircle2 } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from "@/components/ui/card";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";

interface DemoModalProps {
    open: boolean;
    onOpenChange: (open: boolean) => void;
}

export function DemoModal({ open, onOpenChange }: DemoModalProps) {
    if (!open) return null;

    return (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-background/80 backdrop-blur-sm animate-in fade-in-0">
            <div className="relative w-full max-w-3xl">
                <Button
                    variant="ghost"
                    size="icon"
                    className="absolute right-4 top-4 z-10"
                    onClick={() => onOpenChange(false)}
                >
                    <X className="h-4 w-4" />
                </Button>

                <Card className="full shadow-2xl border-2">
                    <CardHeader>
                        <CardTitle className="text-2xl">ClauseLens Capabilities</CardTitle>
                        <CardDescription>See how our AI agent breaks down complex contracts.</CardDescription>
                    </CardHeader>
                    <CardContent>
                        <Tabs defaultValue="analyze" className="w-full">
                            <TabsList className="grid w-full grid-cols-3">
                                <TabsTrigger value="analyze">1. Extraction</TabsTrigger>
                                <TabsTrigger value="risks">2. Risk Detection</TabsTrigger>
                                <TabsTrigger value="negotiation">3. Negotiation</TabsTrigger>
                            </TabsList>

                            <div className="mt-6 min-h-[300px] rounded-lg border bg-muted/30 p-6">
                                <TabsContent value="analyze" className="space-y-4 data-[state=active]:animate-in data-[state=active]:fade-in-0 data-[state=active]:slide-in-from-left-2">
                                    <div className="flex items-start gap-4">
                                        <div className="rounded-full bg-blue-100 p-2 text-blue-600 dark:bg-blue-900/30 dark:text-blue-400">
                                            <FileText className="h-6 w-6" />
                                        </div>
                                        <div>
                                            <h3 className="font-semibold text-lg">Smart Extraction</h3>
                                            <p className="text-muted-foreground">Upload any PDF or paste text. Our agents instantly identify:</p>
                                            <ul className="mt-2 space-y-2">
                                                <li className="flex items-center gap-2 text-sm">
                                                    <CheckCircle2 className="h-4 w-4 text-green-500" /> Parties & Roles (Buyer, Vendor, etc.)
                                                </li>
                                                <li className="flex items-center gap-2 text-sm">
                                                    <CheckCircle2 className="h-4 w-4 text-green-500" /> Key Dates & Deadlines
                                                </li>
                                                <li className="flex items-center gap-2 text-sm">
                                                    <CheckCircle2 className="h-4 w-4 text-green-500" /> Specific Obligations
                                                </li>
                                            </ul>
                                        </div>
                                    </div>
                                    <div className="rounded border bg-card p-3 font-mono text-xs text-muted-foreground shadow-sm">
                                        {`{
  "role": "Vendor",
  "parties": ["TechFlow Inc", "AlphaCorp"],
  "effective_date": "2024-01-20",
  "obligations": [
    { "action": "deliver source code", "due": "upon completion" }
  ]
}`}
                                    </div>
                                </TabsContent>

                                <TabsContent value="risks" className="space-y-4 data-[state=active]:animate-in data-[state=active]:fade-in-0 data-[state=active]:slide-in-from-right-2">
                                    <div className="flex items-start gap-4">
                                        <div className="rounded-full bg-red-100 p-2 text-red-600 dark:bg-red-900/30 dark:text-red-400">
                                            <ShieldAlert className="h-6 w-6" />
                                        </div>
                                        <div>
                                            <h3 className="font-semibold text-lg">Risk Analysis Engine</h3>
                                            <p className="text-muted-foreground">We flag dangerous clauses based on your role.</p>
                                            <div className="mt-4 grid gap-3">
                                                <div className="rounded-md border-l-4 border-red-500 bg-red-50 p-3 dark:bg-red-950/20">
                                                    <p className="font-medium text-red-700 dark:text-red-400">Critical: Unlimited Indemnity</p>
                                                    <p className="text-sm text-red-600/80 dark:text-red-400/80">"Provider shall indemnify Client against ALL claims..."</p>
                                                </div>
                                                <div className="rounded-md border-l-4 border-yellow-500 bg-yellow-50 p-3 dark:bg-yellow-950/20">
                                                    <p className="font-medium text-yellow-700 dark:text-yellow-400">Warning: 60 Day Payment Terms</p>
                                                    <p className="text-sm text-yellow-600/80 dark:text-yellow-400/80">Standard is usually 30 days.</p>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                </TabsContent>

                                <TabsContent value="negotiation" className="space-y-4 data-[state=active]:animate-in data-[state=active]:fade-in-0 data-[state=active]:slide-in-from-bottom-2">
                                    <div className="flex items-start gap-4">
                                        <div className="rounded-full bg-green-100 p-2 text-green-600 dark:bg-green-900/30 dark:text-green-400">
                                            <BadgeDollarSign className="h-6 w-6" />
                                        </div>
                                        <div>
                                            <h3 className="font-semibold text-lg">Automated Negotiation</h3>
                                            <p className="text-muted-foreground">Get ready-to-send counter-proposals.</p>

                                            <div className="mt-4 space-y-3">
                                                <div className="flex flex-col gap-1 rounded-lg border bg-card p-3 shadow-sm">
                                                    <span className="text-xs font-bold text-muted-foreground uppercase">The Ask</span>
                                                    <p className="text-sm">"Cap indemnity at 12 months fees."</p>
                                                </div>
                                                <div className="flex flex-col gap-1 rounded-lg border bg-card p-3 shadow-sm">
                                                    <span className="text-xs font-bold text-muted-foreground uppercase">Fallback Position</span>
                                                    <p className="text-sm">"Cap at 2x total contract value + carve-outs for IP."</p>
                                                </div>
                                            </div>
                                        </div>
                                    </div>
                                    <Button className="w-full mt-2" variant="secondary">Generate Email Draft</Button>
                                </TabsContent>
                            </div>
                        </Tabs>
                    </CardContent>
                    <CardFooter className="flex justify-between bg-muted/20 p-6">
                        <Button variant="outline" onClick={() => onOpenChange(false)}>Close Demo</Button>
                        <Button onClick={() => window.location.href = '/analyze'}>Try it Live</Button>
                    </CardFooter>
                </Card>
            </div>
        </div>
    );
}
