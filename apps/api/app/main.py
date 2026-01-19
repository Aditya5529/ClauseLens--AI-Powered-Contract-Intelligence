from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import logfire
import uuid
import time
from typing import Optional

app = FastAPI(title="ClauseLens API")

logfire.configure()
logfire.instrument_fastapi(app)

@app.middleware("http")
async def add_request_id(request: Request, call_next):
    request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
    request.state.request_id = request_id
    # In recent FastAPI/Starlette, middleware is async
    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    return response

# Handle common errors with stable envelope
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    request_id = getattr(request.state, "request_id", "unknown")
    # Log the error
    logfire.error(f"Global exception: {exc}", request_id=request_id)
    
    return JSONResponse(
        status_code=500,
        content={
            "code": "INTERNAL_ERROR",
            "message": str(exc),
            "request_id": request_id
        }
    )

@app.get("/health")
async def health():
    return {"status": "ok"}
