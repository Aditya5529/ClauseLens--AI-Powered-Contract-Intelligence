from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import logfire
import uuid
from app.database import init_db
from app.database import init_db
from app.routers import analyze, compare, exports, qa

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await init_db()
    yield
    # Shutdown

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="ClauseLens API", lifespan=lifespan)

# Allow direct browser calls (Option A)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# logfire.configure(send_to_logfire='if-token-present')
# logfire.instrument_fastapi(app)

app.include_router(analyze.router, prefix="/api")
app.include_router(compare.router, prefix="/api")
app.include_router(exports.router, prefix="/api")
app.include_router(qa.router, prefix="/api")

@app.middleware("http")
async def add_request_id(request: Request, call_next):
    request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))
    request.state.request_id = request_id
    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    return response

# Handle common errors with stable envelope envelopes
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    request_id = getattr(request.state, "request_id", "unknown")
    # Log the error using print since logfire is disabled
    print(f"Global exception: {exc}")
    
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
