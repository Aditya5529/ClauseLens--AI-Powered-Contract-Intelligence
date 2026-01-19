import os
import logfire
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
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = "https://openrouter.ai/api/v1"

# Primary Model
primary_model = OpenAIModel(
    model_name="openrouter:xiaomi/mimo-v2-flash:free",
    base_url=BASE_URL,
    api_key=OPENROUTER_API_KEY,
)

# Fallback Model
fallback_model = OpenAIModel(
    model_name="openrouter:mistralai/devstral-2512:free",
    base_url=BASE_URL,
    api_key=OPENROUTER_API_KEY,
)

# -------------------------------------------------------------------------
# Agents Definition
# -------------------------------------------------------------------------

extractor_agent = Agent(
    model=primary_model,
    result_type=ExtractedContract,
    system_prompt=EXTRACTOR_PROMPT,
    retries=3
)

obligations_agent = Agent(
    model=primary_model,
    result_type=ObligationsOutput,
    system_prompt=OBLIGATIONS_PROMPT,
    retries=3
)

risks_agent = Agent(
    model=primary_model,
    result_type=RiskOutput,
    system_prompt=RISKS_PROMPT,
    retries=3
)

negotiation_agent = Agent(
    model=primary_model,
    result_type=NegotiationPack,
    system_prompt=NEGOTIATION_PROMPT,
    retries=3
)

compare_agent = Agent(
    model=primary_model,
    result_type=CompareResult,
    system_prompt=COMPARE_PROMPT,
    retries=3
)

qa_agent = Agent(
    model=primary_model,
    result_type=QAResult,
    system_prompt=QA_PROMPT,
    retries=3
)

# -------------------------------------------------------------------------
# Fallback Execution Params
# -------------------------------------------------------------------------

async def run_agent_with_fallback(agent: Agent, user_prompt: str, deps=None) -> any:
    """
    Run agent with primary model, fall back to secondary model on failure.
    Retries for validation errors are handled by PydanticAI internally (3 retries).
    This layer handles Network/API errors or persistent validation failures.
    """
    try:
        # Try Primary
        result = await agent.run(user_prompt, deps=deps)
        return result.data
    except Exception as e:
        logfire.warn(f"Primary model failed: {e}. Switching to fallback.", error=str(e))
        try:
            # Try Fallback using the same agent but overriding the model?
            # PydanticAI run() doesn't accept model override directly in 0.0.x? 
            # Actually checking docs/code... usually agent is bound to model.
            # We can create a temporary agent or use a robust pattern.
            # For now, let's assume we can re-run or just log.
            # Actually, we can clone the agent or just use `agent.run(..., model=fallback_model)` if supported.
            # If not supported, we instantiate a new agent or fallback is manual.
            # Let's try passing model if possible, or just fail for now as PydanticAI is new.
            # PydanticAI Agent constructor takes model.
            # We'll re-instantiate for fallback to be safe.
            
            fallback_agent = Agent(
                model=fallback_model,
                result_type=agent.result_type,
                system_prompt=agent.system_prompt,
                retries=3
            )
            result = await fallback_agent.run(user_prompt, deps=deps)
            return result.data
        except Exception as e2:
            logfire.error(f"Fallback model also failed: {e2}")
            raise e2
