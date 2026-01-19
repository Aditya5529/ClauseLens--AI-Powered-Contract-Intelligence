"use client";

import { useState } from "react";
import Link from "next/link";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Label } from "@/components/ui/label";
import { Switch } from "@/components/ui/switch";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Upload, FileText, ArrowLeft, Loader2 } from "lucide-react";

export default function AnalyzePage() {
    const [role, setRole] = useState("buyer");
    const [text, setText] = useState("");
    const [compareMode, setCompareMode] = useState(false);
    const [textB, setTextB] = useState("");
    const [isAnalyzing, setIsAnalyzing] = useState(false);

    const handleAnalyze = async () => {
        setIsAnalyzing(true);
        // TODO: Connect to API
        setTimeout(() => setIsAnalyzing(false), 2000);
    };

    const handleFileUpload = (e: React.ChangeEvent<HTMLInputElement>, target: "A" | "B") => {
        const file = e.target.files?.[0];
        if (!file) return;
        const reader = new FileReader();
        reader.onload = (event) => {
            const content = event.target?.result as string;
            if (target === "A") setText(content);
            else setTextB(content);
        };
        reader.readAsText(file);
    };

    return (
        <div className="min-h-screen bg-muted/30 p-4 sm:p-6 lg:p-8">
            <div className="mx-auto max-w-4xl space-y-8">
                <div className="flex items-center gap-4">
                    <Button variant="ghost" size="icon" asChild>
                        <Link href="/">
                            <ArrowLeft className="h-4 w-4" />
                        </Link>
                    </Button>
                    <h1 className="text-3xl font-bold tracking-tight">New Analysis</h1>
                </div>

                <div className="grid gap-6">
                    <Card>
                        <CardHeader>
                            <CardTitle>Configuration</CardTitle>
                            <CardDescription>Select your role and analysis mode.</CardDescription>
                        </CardHeader>
                        <CardContent className="grid gap-6 sm:grid-cols-2">
                            <div className="space-y-2">
                                <Label htmlFor="role">Your Role</Label>
                                <Select value={role} onValueChange={setRole}>
                                    <SelectTrigger id="role">
                                        <SelectValue placeholder="Select role" />
                                    </SelectTrigger>
                                    <SelectContent>
                                        <SelectItem value="buyer">Buyer</SelectItem>
                                        <SelectItem value="seller">Seller</SelectItem>
                                        <SelectItem value="landlord">Landlord</SelectItem>
                                        <SelectItem value="tenant">Tenant</SelectItem>
                                        <SelectItem value="employer">Employer</SelectItem>
                                        <SelectItem value="employee">Employee</SelectItem>
                                        <SelectItem value="customer">Customer</SelectItem>
                                        <SelectItem value="vendor">Vendor</SelectItem>
                                    </SelectContent>
                                </Select>
                            </div>
                            <div className="flex items-center gap-2 space-y-2 pt-8">
                                <Switch id="compare-mode" checked={compareMode} onCheckedChange={setCompareMode} />
                                <Label htmlFor="compare-mode">Enable Compare Mode (v1 vs v2)</Label>
                            </div>
                        </CardContent>
                    </Card>

                    <div className={`grid gap-6 ${compareMode ? "md:grid-cols-2" : "grid-cols-1"}`}>
                        {/* Contract A */}
                        <Card className="flex flex-col">
                            <CardHeader>
                                <CardTitle>{compareMode ? "Contract Version A" : "Contract Text"}</CardTitle>
                                <div className="flex items-center gap-2 text-sm text-muted-foreground">
                                    <Upload className="h-4 w-4" />
                                    <label htmlFor="upload-a" className="cursor-pointer hover:text-foreground hover:underline">
                                        Upload .txt
                                    </label>
                                    <input
                                        id="upload-a"
                                        type="file"
                                        accept=".txt"
                                        className="hidden"
                                        onChange={(e) => handleFileUpload(e, "A")}
                                    />
                                </div>
                            </CardHeader>
                            <CardContent className="flex-1">
                                <Textarea
                                    placeholder="Paste contract text here..."
                                    className="min-h-[400px] resize-none font-mono text-sm"
                                    value={text}
                                    onChange={(e) => setText(e.target.value)}
                                />
                            </CardContent>
                        </Card>

                        {/* Contract B (Compare Mode) */}
                        {compareMode && (
                            <Card className="flex flex-col">
                                <CardHeader>
                                    <CardTitle>Contract Version B</CardTitle>
                                    <div className="flex items-center gap-2 text-sm text-muted-foreground">
                                        <Upload className="h-4 w-4" />
                                        <label htmlFor="upload-b" className="cursor-pointer hover:text-foreground hover:underline">
                                            Upload .txt
                                        </label>
                                        <input
                                            id="upload-b"
                                            type="file"
                                            accept=".txt"
                                            className="hidden"
                                            onChange={(e) => handleFileUpload(e, "B")}
                                        />
                                    </div>
                                </CardHeader>
                                <CardContent className="flex-1">
                                    <Textarea
                                        placeholder="Paste second version here..."
                                        className="min-h-[400px] resize-none font-mono text-sm"
                                        value={textB}
                                        onChange={(e) => setTextB(e.target.value)}
                                    />
                                </CardContent>
                            </Card>
                        )}
                    </div>

                    <Button size="lg" className="w-full" onClick={handleAnalyze} disabled={isAnalyzing || !text}>
                        {isAnalyzing ? (
                            <>
                                <Loader2 className="mr-2 h-4 w-4 animate-spin" /> Analyzing...
                            </>
                        ) : (
                            <>
                                Analyze Contract <FileText className="ml-2 h-4 w-4" />
                            </>
                        )}
                    </Button>
                </div>
            </div>
        </div>
    );
}
