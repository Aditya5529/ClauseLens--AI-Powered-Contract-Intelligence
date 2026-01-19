import {
    Table,
    TableBody,
    TableCell,
    TableHead,
    TableHeader,
    TableRow,
} from "@/components/ui/table";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

interface Obligation {
    id: string;
    owner_side: string;
    action: string;
    due_date?: string | null;
    trigger_event?: string | null;
    clause_ref: { label: string; excerpt: string };
}

interface ObligationsListProps {
    obligations?: Obligation[];
}

export function ObligationsList({ obligations }: ObligationsListProps) {
    if (!obligations?.length) {
        return <div className="text-muted-foreground">No obligations found.</div>;
    }

    return (
        <Card>
            <CardHeader>
                <CardTitle>Extracted Obligations ({obligations.length})</CardTitle>
            </CardHeader>
            <CardContent>
                <Table>
                    <TableHeader>
                        <TableRow>
                            <TableHead>ID</TableHead>
                            <TableHead>Owner</TableHead>
                            <TableHead>Action</TableHead>
                            <TableHead>Due Date</TableHead>
                            <TableHead>Clause</TableHead>
                        </TableRow>
                    </TableHeader>
                    <TableBody>
                        {obligations.map((obl) => (
                            <TableRow key={obl.id}>
                                <TableCell className="font-mono text-xs">{obl.id}</TableCell>
                                <TableCell>
                                    <Badge variant={obl.owner_side === "us" ? "default" : "outline"}>
                                        {obl.owner_side}
                                    </Badge>
                                </TableCell>
                                <TableCell className="max-w-md">{obl.action}</TableCell>
                                <TableCell className="whitespace-nowrap">
                                    {obl.due_date ? (
                                        <span className="font-medium text-blue-600">{obl.due_date}</span>
                                    ) : (
                                        <span className="text-muted-foreground">-</span>
                                    )}
                                </TableCell>
                                <TableCell title={obl.clause_ref.excerpt}>
                                    <Badge variant="secondary" className="cursor-help">
                                        {obl.clause_ref.label}
                                    </Badge>
                                </TableCell>
                            </TableRow>
                        ))}
                    </TableBody>
                </Table>
            </CardContent>
        </Card>
    );
}
