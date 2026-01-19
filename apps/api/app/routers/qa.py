from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.models import Analysis
from app.agent import qa_agent, run_agent_with_fallback
from app.schemas import QAResult, ContractRole
import logfire

router = APIRouter()

class QARequest(BaseModel):
    analysis_id: str
    question: str

@router.post("/qa", response_model=QAResult)
async def ask_question(request: QARequest, db: AsyncSession = Depends(get_db)):
    result = await db.get(Analysis, request.analysis_id)
    if not result:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    contract_text = result.contract_text
    # Simple chunking/truncation if needed. For now, pass whole text if fits.
    # We'll truncate to 40k chars to be safe for typical models (approx 10k tokens).
    # Mimo-v2-flash has large context? Assuming 32k or more.
    # We'll pass first 50000 chars.
    context = contract_text[:50000]
    
    prompt = (
        f"Answer the user's question about the contract. \n"
        f"ROLE: {result.role}\n"
        f"CONTRACT TEXT:\n{context}\n\n"
        f"QUESTION: {request.question}"
    )
    
    qa_result: QAResult = await run_agent_with_fallback(qa_agent, prompt, result_type=QAResult)
    return qa_result
