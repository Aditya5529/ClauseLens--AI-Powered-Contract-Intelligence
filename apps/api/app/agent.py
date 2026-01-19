import os
import logfire
import json
from pydantic_ai import Agent, ModelRetry, RunContext
from pydantic_ai.models.openai import OpenAIModel
from dotenv import load_dotenv
from app.schemas import (
    ExtractedContract, ObligationsOutput, RiskOutput, NegotiationPack, 
    CompareResult, QAResult
)
from app.prompts import (
    EXTRACTOR_PROMPT, OBLIGATIONS_PROMPT, RISKS_PROMPT, 
    NEGOTIATION_PROMPT, COMPARE_PROMPT, QA_PROMPT
)

load_dotenv()

# Configure Models
os.environ["OPENAI_API_KEY"] = os.getenv("OPENROUTER_API_KEY")
os.environ["OPENAI_BASE_URL"] = "https://openrouter.ai/api/v1"

# Primary Model
primary_model = OpenAIModel(
    model_name="xiaomi/mimo-v2-flash:free",
)

# Fallback Model
fallback_model = OpenAIModel(
    model_name="mistralai/devstral-2512:free",
)

# -------------------------------------------------------------------------
# Agents Definition
# -------------------------------------------------------------------------

extractor_agent = Agent[ExtractedContract](
    model=primary_model,
    system_prompt=EXTRACTOR_PROMPT,
    retries=3
)
extractor_agent.custom_system_prompt = EXTRACTOR_PROMPT

obligations_agent = Agent[ObligationsOutput](
    model=primary_model,
    system_prompt=OBLIGATIONS_PROMPT,
    retries=3
)
obligations_agent.custom_system_prompt = OBLIGATIONS_PROMPT

risks_agent = Agent[RiskOutput](
    model=primary_model,
    system_prompt=RISKS_PROMPT,
    retries=3
)
risks_agent.custom_system_prompt = RISKS_PROMPT

negotiation_agent = Agent[NegotiationPack](
    model=primary_model,
    system_prompt=NEGOTIATION_PROMPT,
    retries=3
)
negotiation_agent.custom_system_prompt = NEGOTIATION_PROMPT

compare_agent = Agent[CompareResult](
    model=primary_model,
    system_prompt=COMPARE_PROMPT,
    retries=3
)
compare_agent.custom_system_prompt = COMPARE_PROMPT

qa_agent = Agent[QAResult](
    model=primary_model,
    system_prompt=QA_PROMPT,
    retries=3
)
qa_agent.custom_system_prompt = QA_PROMPT

# -------------------------------------------------------------------------
# Fallback Execution Params
# -------------------------------------------------------------------------

async def run_agent_with_fallback(agent: Agent, user_prompt: str, result_type: type = str, deps=None) -> any:
    """
    Run agent with primary model, fall back to secondary model on failure.
    Robustly handles return types (data vs output) and auto-parses JSON if needed.
    """
    
    async def extract_result(run_result, target_type):
        # 1. Try standard 'data' (PydanticAI standard)
        if hasattr(run_result, 'data'):
            return run_result.data
            
        # 2. Try 'output' (Seen in installed version)
        if hasattr(run_result, 'output'):
            val = run_result.output
            # If we got a string but expect a model, parse it
            if isinstance(val, str) and target_type != str and hasattr(target_type, 'model_validate_json'):
                try:
                    # Clean potential markdown code blocks
                    cleaned_val = val.strip()
                    if cleaned_val.startswith("```json"):
                        cleaned_val = cleaned_val[7:]
                    if cleaned_val.startswith("```"):
                        cleaned_val = cleaned_val[3:]
                    if cleaned_val.endswith("```"):
                        cleaned_val = cleaned_val[:-3]
                    cleaned_val = cleaned_val.strip()
                    
                    return target_type.model_validate_json(cleaned_val)
                except Exception as parse_err:
                    logfire.warn(f"Failed to parse string output to {target_type}: {parse_err}")
                    # Return raw string if parsing fails, better than crashing?
                    # Or maybe raise error? Raising error is safer for logic flow.
                    raise parse_err
            return val
            
        return None

    try:
        # Try Primary
        result = await agent.run(user_prompt, deps=deps)
        return await extract_result(result, result_type)
        
    except Exception as e:
        logfire.warn(f"Primary model failed: {e}. Switching to fallback.", error=str(e))
        try:
            sys_prompt = getattr(agent, 'custom_system_prompt', "You are a helpful assistant.")
            
            fallback_agent = Agent[result_type](
                model=fallback_model,
                system_prompt=sys_prompt,
                retries=3
            )
            
            result = await fallback_agent.run(user_prompt, deps=deps)
            return await extract_result(result, result_type)
            
        except Exception as e2:
            logfire.error(f"Fallback model also failed: {e2}")
            # If strictly failing, maybe return empty object if possible?
            # No, raise error so 500 is honest, or handle upstream.
            raise e2
