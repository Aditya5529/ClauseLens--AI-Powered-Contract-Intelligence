import {
    Card,
    CardContent,
    CardDescription,
    CardHeader,
    CardTitle,
} from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Copy, Mail } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";

interface NegotiationItem {
    issue: string;
    ask: string;
    fallback: string;
    walk_away: string;
    clause_ref: { label: string; excerpt: string };
}

interface NegotiationPackProps {
    items: NegotiationItem[];
    email_draft: string;
}

export function NegotiationPack({ items, email_draft }: NegotiationPackProps) {
    if (!items?.length) {
        return <div className="text-muted-foreground">No negotiation strategies generated.</div>;
    }

    return (
        <div className="space-y-6">
            <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
                {items.map((item, i) => (
                    <Card key={i} className="flex flex-col">
                        <CardHeader className="pb-3">
                            <CardTitle className="text-base">{item.issue}</CardTitle>
                            <CardDescription className="text-xs truncate" title={item.clause_ref.excerpt}>
                                Ref: {item.clause_ref.label}
                            </CardDescription>
                        </CardHeader>
                        <CardContent className="flex-1 space-y-3 text-sm">
                            <div>
                                <Badge variant="default" className="bg-green-600 hover:bg-green-700 mb-1">Ask</Badge>
                                <p>{item.ask}</p>
                            </div>
                            <div>
                                <Badge variant="outline" className="text-yellow-600 border-yellow-600 mb-1">Fallback</Badge>
                                <p className="text-muted-foreground">{item.fallback}</p>
                            </div>
                            <div>
                                <Badge variant="destructive" className="mb-1">Walk Away</Badge>
                                <p className="text-muted-foreground">{item.walk_away}</p>
                            </div>
                        </CardContent>
                    </Card>
                ))}
            </div>

            <Card>
                <CardHeader>
                    <CardTitle className="flex items-center gap-2">
                        <Mail className="h-5 w-5" /> Negotiation Email Draft
                    </CardTitle>
                    <CardDescription>Auto-generated email to send to the counterparty.</CardDescription>
                </CardHeader>
                <CardContent className="space-y-4">
                    <Textarea
                        readOnly
                        value={email_draft}
                        className="min-h-[300px] font-mono text-sm bg-muted/20"
                    />
                    <Button variant="outline" onClick={() => navigator.clipboard.writeText(email_draft)}>
                        <Copy className="mr-2 h-4 w-4" /> Copy to Clipboard
                    </Button>
                </CardContent>
            </Card>
        </div>
    );
}
