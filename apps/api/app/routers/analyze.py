from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas import AnalysisResult, ContractRole, ExtractedContract, ObligationsOutput, RiskOutput, Scores, Obligation, RiskFlag, NegotiationItem, RiskCategory
from app.agent import (
    extractor_agent, obligations_agent, risks_agent, 
    run_agent_with_fallback
)
from app.models import Analysis
from pydantic import BaseModel
import logfire
import uuid

router = APIRouter()

class AnalyzeRequest(BaseModel):
    text: str
    role: ContractRole

@router.post("/analyze", response_model=AnalysisResult)
async def analyze_contract(
    request: AnalyzeRequest, 
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):
    request_id = str(uuid.uuid4())
    logfire.info(f"Starting analysis {request_id} for role {request.role}")

    try:
        # 1. Extractor
        extracted: ExtractedContract = await run_agent_with_fallback(
            extractor_agent, 
            f"Analyze this contract text. ROLE: {request.role.value}\n\n{request.text[:50000]}" # Truncate for safety
        )
        
        # 2. Obligations
        obligations_out: ObligationsOutput = await run_agent_with_fallback(
            obligations_agent,
            f"Extract obligations. ROLE: {request.role.value}\n\n{request.text[:50000]}"
        )

        # 3. Risks
        risks_out: RiskOutput = await run_agent_with_fallback(
            risks_agent,
            f"Identify risks. ROLE: {request.role.value}\n\n{request.text[:50000]}"
        )

        # TODO: Negotiation Pack later (M8) or now if critical. 
        # Requirement says "Analyze -> agent pipeline produces ... AnalysisResult". 
        # AnalysisResult includes negotiation_pack. 
        # For M5, we can return empty negotiation pack or basic stub?
        # Let's run it if it's fast enough, but M8 is specific. 
        # I'll populate it with empty list for now to satisfy schema.
        
        # Construct Result
        # Summary comes from extractor? No, Extractor output doesn't have summary field. 
        # AnalysisResult needs summary.
        # We can use risks description or synthesize one? 
        # Or add Summary to Extractor prompt?
        # Extractor prompt has "key snippets". 
        # I'll create a simple summary from the first few key snippets or just "Analysis for {role}".
        # Actually, let's just put a placeholder or basic string.
        
        summary_text = f"Analysis for {request.role.value}. Detected {len(risks_out.risks)} risks and {len(obligations_out.obligations)} obligations."

        analysis_result = AnalysisResult(
            id=request_id,
            summary=summary_text,
            role=request.role,
            scores=risks_out.scores,
            obligations=obligations_out.obligations,
            risks=risks_out.risks,
            negotiation_pack=[], # Filled in negotiation stage
            missing_clauses=risks_out.missing_clauses,
            key_dates=[]
        )

        # Persist to DB
        db_analysis = Analysis(
            id=request_id,
            role=request.role.value,
            contract_text=request.text,
            summary=analysis_result.summary,
            scores=analysis_result.scores.model_dump(),
            obligations=[o.model_dump() for o in analysis_result.obligations],
            risks=[r.model_dump() for r in analysis_result.risks],
            negotiation_pack=[],
            missing_clauses=[m.value for m in analysis_result.missing_clauses],
            contract_type_guess=extracted.contract_type_guess,
            parties=[p.model_dump() for p in extracted.parties]
        )
        db.add(db_analysis)
        await db.commit()

        return analysis_result

    except Exception as e:
        logfire.error(f"Analysis failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/analysis/{id}", response_model=AnalysisResult)
async def get_analysis(
    id: str,
    db: AsyncSession = Depends(get_db)
):
    result = await db.get(Analysis, id)
    if not result:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    # Map DB model back to Pydantic schema
    # Negotiation pack default handling if None
    neg_pack = result.negotiation_pack if result.negotiation_pack else []
    
    return AnalysisResult(
        id=result.id,
        summary=result.summary if result.summary else "",
        role=ContractRole(result.role),
        scores=Scores(**result.scores) if result.scores else Scores(overall=0, by_category={}),
        obligations=[Obligation(**o) for o in (result.obligations or [])],
        risks=[RiskFlag(**r) for r in (result.risks or [])],
        negotiation_pack=[NegotiationItem(**i) for i in neg_pack],
        missing_clauses=[RiskCategory(m) for m in (result.missing_clauses or [])],
        key_dates=result.key_dates or []
    )
