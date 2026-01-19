"use client";

import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardFooter, CardHeader, CardTitle } from "@/components/ui/card";
import { ScrollArea } from "@/components/ui/scroll-area";
import { Input } from "@/components/ui/input";
import { MessageCircle, X, Send, User, Bot, Loader2 } from "lucide-react";
import { getApiUrl } from "@/lib/utils";

interface Message {
    role: "user" | "assistant";
    content: string;
}

export function ChatInterface({ analysisId }: { analysisId: string }) {
    const [isOpen, setIsOpen] = useState(false);
    const [messages, setMessages] = useState<Message[]>([]);
    const [input, setInput] = useState("");
    const [isLoading, setIsLoading] = useState(false);

    const sendMessage = async () => {
        if (!input.trim() || isLoading) return;

        const userMsg = input;
        setMessages((prev) => [...prev, { role: "user", content: userMsg }]);
        setInput("");
        setIsLoading(true);

        try {
            const res = await fetch(getApiUrl("/api/qa"), {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ analysis_id: analysisId, question: userMsg }),
            });

            if (!res.ok) throw new Error("Failed to get answer");

            const data = await res.json();
            // data is QAResult { answer, answer_found, clause_ref }
            let content = data.answer;
            if (data.clause_ref) {
                content += `\n\nReference: ${data.clause_ref.label} - "${data.clause_ref.excerpt}"`;
            }

            setMessages((prev) => [...prev, { role: "assistant", content }]);
        } catch (err) {
            setMessages((prev) => [...prev, { role: "assistant", content: "Error: Could not retrieve answer." }]);
        } finally {
            setIsLoading(false);
        }
    };

    if (!isOpen) {
        return (
            <Button
                className="fixed bottom-6 right-6 h-14 w-14 rounded-full shadow-lg"
                onClick={() => setIsOpen(true)}
            >
                <MessageCircle className="h-6 w-6" />
            </Button>
        );
    }

    return (
        <Card className="fixed bottom-6 right-6 z-50 flex h-[500px] w-[350px] flex-col shadow-xl">
            <CardHeader className="flex flex-row items-center justify-between border-b px-4 py-3">
                <CardTitle className="text-sm font-medium">Chat with Contract</CardTitle>
                <Button variant="ghost" size="icon" className="h-8 w-8" onClick={() => setIsOpen(false)}>
                    <X className="h-4 w-4" />
                </Button>
            </CardHeader>

            <CardContent className="flex-1 overflow-hidden p-0">
                <ScrollArea className="h-full p-4">
                    <div className="space-y-4">
                        {messages.length === 0 && (
                            <div className="mt-8 text-center text-sm text-muted-foreground">
                                Ask specific questions about clauses, dates, or risks.
                            </div>
                        )}
                        {messages.map((m, i) => (
                            <div key={i} className={`flex gap-3 ${m.role === "user" ? "justify-end" : "justify-start"}`}>
                                {m.role === "assistant" && <div className="mt-1 flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-primary/10"><Bot className="h-4 w-4 text-primary" /></div>}
                                <div className={`rounded-lg px-3 py-2 text-sm max-w-[80%] ${m.role === "user" ? "bg-primary text-primary-foreground" : "bg-muted"}`}>
                                    {m.content}
                                </div>
                            </div>
                        ))}
                        {isLoading && (
                            <div className="flex gap-3 justify-start">
                                <div className="mt-1 flex h-6 w-6 shrink-0 items-center justify-center rounded-full bg-primary/10"><Bot className="h-4 w-4 text-primary" /></div>
                                <div className="flex items-center rounded-lg bg-muted px-3 py-2">
                                    <Loader2 className="h-4 w-4 animate-spin text-muted-foreground" />
                                </div>
                            </div>
                        )}
                    </div>
                </ScrollArea>
            </CardContent>

            <CardFooter className="border-t p-3">
                <form
                    className="flex w-full gap-2"
                    onSubmit={(e) => { e.preventDefault(); sendMessage(); }}
                >
                    <Input
                        placeholder="Ask a question..."
                        value={input}
                        onChange={(e) => setInput(e.target.value)}
                        disabled={isLoading}
                    />
                    <Button type="submit" size="icon" disabled={isLoading || !input.trim()}>
                        <Send className="h-4 w-4" />
                    </Button>
                </form>
            </CardFooter>
        </Card>
    );
}
