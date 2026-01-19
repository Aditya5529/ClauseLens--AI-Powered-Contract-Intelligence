from fastapi import APIRouter, HTTPException
from app.schemas import CompareResult, ContractRole
from app.agent import compare_agent, run_agent_with_fallback
from pydantic import BaseModel
import logfire

router = APIRouter()

class CompareRequest(BaseModel):
    role: ContractRole
    text_a: str
    text_b: str

@router.post("/compare", response_model=CompareResult)
async def compare_contracts(request: CompareRequest):
    logfire.info(f"Starting comparison for role {request.role}")
    
    try:
        # Prompt for comparison
        prompt = (
            f"Compare CONTRACT A vs CONTRACT B for ROLE: {request.role.value}\n\n"
            f"--- CONTRACT A ---\n{request.text_a[:20000]}\n\n"
            f"--- CONTRACT B ---\n{request.text_b[:20000]}"
        )
        
        result: CompareResult = await run_agent_with_fallback(compare_agent, prompt)
        return result

    except Exception as e:
        logfire.error(f"Comparison failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))
