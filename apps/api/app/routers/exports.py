from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import Response, HTMLResponse
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.models import Analysis
import csv
import io
import json
from datetime import datetime

router = APIRouter()

@router.get("/analysis/{id}/ics")
async def export_ics(id: str, db: AsyncSession = Depends(get_db)):
    result = await db.get(Analysis, id)
    if not result:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    obligations = result.obligations or []
    
    ics_content = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//ClauseLens//Contract Obligations//EN"]
    
    for obl in obligations:
        if obl.get("due_date"):
            # Format date YYYYMMDD if ISO passed
            date_str = obl["due_date"].replace("-", "")
            summary = f"Contract Obligation: {obl['action'][:50]}..."
            description = f"Action: {obl['action']}\\nTrigger: {obl.get('trigger_event')}\\nClause: {obl['clause_ref']['label']}"
            
            ics_content.append("BEGIN:VEVENT")
            ics_content.append(f"UID:obl-{obl['id']}@clauselens.com")
            ics_content.append(f"DTSTAMP:{datetime.now().strftime('%Y%m%dT%H%M%SZ')}")
            ics_content.append(f"DTSTART;VALUE=DATE:{date_str}")
            ics_content.append(f"SUMMARY:{summary}")
            ics_content.append(f"DESCRIPTION:{description}")
            ics_content.append("END:VEVENT")
            
    ics_content.append("END:VCALENDAR")
    
    return Response(
        content="\n".join(ics_content),
        media_type="text/calendar",
        headers={"Content-Disposition": f"attachment; filename=obligations-{id}.ics"}
    )

@router.get("/analysis/{id}/csv")
async def export_csv(id: str, db: AsyncSession = Depends(get_db)):
    result = await db.get(Analysis, id)
    if not result:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    output = io.StringIO()
    writer = csv.writer(output)
    
    # Headers logic: Obligations then Risks
    writer.writerow(["Type", "ID", "Category/Owner", "Description/Action", "Clause Label", "Clause Excerpt", "Severity/Priority"])
    
    for obl in (result.obligations or []):
        writer.writerow(["Obligation", obl["id"], obl["owner_side"], obl["action"], obl["clause_ref"]["label"], obl["clause_ref"]["excerpt"], ""])
        
    for risk in (result.risks or []):
        writer.writerow(["Risk", risk["id"], risk["category"], risk["description"], risk["clause_ref"]["label"], risk["clause_ref"]["excerpt"], risk["severity"]])

    return Response(
        content=output.getvalue(),
        media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename=analysis-{id}.csv"}
    )

@router.get("/analysis/{id}/report", response_class=HTMLResponse)
async def export_report(id: str, db: AsyncSession = Depends(get_db)):
    result = await db.get(Analysis, id)
    if not result:
        raise HTTPException(status_code=404, detail="Analysis not found")
        
    html = f"""
    <html>
    <head>
        <title>Contract Analysis Report - {id}</title>
        <style>
            body {{ font-family: sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }}
            h1, h2 {{ color: #333; }}
            .summary {{ background: #f4f4f4; padding: 15px; border-radius: 5px; }}
            .item {{ border-bottom: 1px solid #ddd; padding: 10px 0; }}
            .badge {{ padding: 3px 8px; border-radius: 3px; font-size: 0.8em; color: white; }}
            .high {{ background: #e53e3e; }}
            .medium {{ background: #dd6b20; }}
            .low {{ background: #38a169; }}
        </style>
    </head>
    <body>
        <h1>Contract Analysis Report</h1>
        <p><strong>ID:</strong> {id}</p>
        <p><strong>Role:</strong> {result.role}</p>
        
        <div class="summary">
            <h3>Summary</h3>
            <p>{result.summary}</p>
            <p><strong>Overall Score:</strong> {result.scores.get('overall') if result.scores else 'N/A'}/100</p>
        </div>
        
        <h2>Risks</h2>
        {''.join([f'<div class="item"><span class="badge {r["severity"]}">{r["severity"].upper()}</span> <strong>{r["category"]}</strong><br>{r["description"]}</div>' for r in (result.risks or [])])}
        
        <h2>Obligations</h2>
        {''.join([f'<div class="item"><strong>{o["owner_side"].upper()}</strong>: {o["action"]}<br><small>Due: {o.get("due_date") or "N/A"}</small></div>' for o in (result.obligations or [])])}
    </body>
    </html>
    """
    
    return HTMLResponse(content=html)
