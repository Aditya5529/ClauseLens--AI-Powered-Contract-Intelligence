from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas import AnalysisResult, ContractRole, ExtractedContract, ObligationsOutput, RiskOutput, Scores, Obligation, RiskFlag, NegotiationItem, RiskCategory, NegotiationPack
from app.agent import (
    extractor_agent, obligations_agent, risks_agent, negotiation_agent,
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
    print(f"Starting analysis {request_id} for role {request.role}")

    try:
        # 1. Extractor
        print("Step 1: Starting Extractor")
        extracted = None
        try:
            extracted = await run_agent_with_fallback(
                extractor_agent, 
                f"Analyze this contract text. ROLE: {request.role.value}\n\n{request.text[:50000]}", 
                result_type=ExtractedContract
            )
            print("Step 1: Extractor Success")
        except Exception as e:
            print(f"Step 1 Failed: {e}")
            # Fallback default
            extracted = ExtractedContract(role=request.role, contract_type_guess="unknown")

        # 2. Obligations
        print("Step 2: Starting Obligations")
        obligations_out = None
        try:
            obligations_out = await run_agent_with_fallback(
                obligations_agent,
                f"Extract obligations. ROLE: {request.role.value}\n\n{request.text[:50000]}",
                result_type=ObligationsOutput
            )
            print("Step 2: Obligations Success")
        except Exception as e:
            print(f"Step 2 Failed: {e}")
            obligations_out = ObligationsOutput(obligations=[])

        # 3. Risks
        print("Step 3: Starting Risks")
        risks_out = None
        try:
            risks_out = await run_agent_with_fallback(
                risks_agent,
                f"Identify risks. ROLE: {request.role.value}\n\n{request.text[:50000]}",
                result_type=RiskOutput
            )
            print("Step 3: Risks Success")
        except Exception as e:
            print(f"Step 3 Failed: {e}")
            risks_out = RiskOutput(
                role=request.role, 
                scores=Scores(overall=0, by_category={}), 
                risks=[], 
                missing_clauses=[]
            )

        # 4. Negotiation
        print("Step 4: Starting Negotiation")
        negotiation_out = None
        try:
            # Only run negotiation if we have risks
            risks_json = risks_out.model_dump_json() if risks_out else "{}"
            negotiation_out = await run_agent_with_fallback(
                negotiation_agent,
                f"Generate negotiation strategies. ROLE: {request.role.value}\n\nRISKS_JSON: {risks_json}",
                result_type=NegotiationPack
            )
            print("Step 4: Negotiation Success")
        except Exception as e:
            print(f"Step 4 Failed: {e}")
            negotiation_out = NegotiationPack(items=[], negotiation_email_draft="Negotiation analysis unavailable due to error.")

        print("Preparing Response Object")
        summary_text = f"Analysis for {request.role.value}. Detected {len(risks_out.risks)} risks and {len(obligations_out.obligations)} obligations."

        analysis_result = AnalysisResult(
            id=request_id,
            summary=summary_text,
            role=request.role,
            scores=risks_out.scores,
            obligations=obligations_out.obligations,
            risks=risks_out.risks,
            negotiation_pack=negotiation_out,
            missing_clauses=risks_out.missing_clauses,
            key_dates=[]
        )

        # Persist to DB
        print("Persisting to DB")
        db_analysis = Analysis(
            id=request_id,
            role=request.role.value,
            contract_text=request.text,
            summary=analysis_result.summary,
            scores=analysis_result.scores.model_dump(),
            obligations=[o.model_dump() for o in analysis_result.obligations],
            risks=[r.model_dump() for r in analysis_result.risks],
            negotiation_pack=analysis_result.negotiation_pack.model_dump() if analysis_result.negotiation_pack else None,
            missing_clauses=[m for m in analysis_result.missing_clauses],
            contract_type_guess=extracted.contract_type_guess,
            parties=[p.model_dump() for p in extracted.parties]
        )
        db.add(db_analysis)
        print("Committing to DB")
        await db.commit()
        print("Analysis Complete")

        return analysis_result

    except Exception as e:
        import traceback
        print(f"Analysis CRASHED: {e}")
        print(traceback.format_exc())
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
    # Negotiation pack default handling
    neg_pack_data = result.negotiation_pack # JSON dict or None
    neg_pack = NegotiationPack(**neg_pack_data) if neg_pack_data else None

    return AnalysisResult(
        id=result.id,
        summary=result.summary if result.summary else "",
        role=ContractRole(result.role),
        scores=Scores(**result.scores) if result.scores else Scores(overall=0, by_category={}),
        obligations=[Obligation(**o) for o in (result.obligations or [])],
        risks=[RiskFlag(**r) for r in (result.risks or [])],
        negotiation_pack=neg_pack,
        missing_clauses=[str(m) for m in (result.missing_clauses or [])],
        key_dates=result.key_dates or []
    )
