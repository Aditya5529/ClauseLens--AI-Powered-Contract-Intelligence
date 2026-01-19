from fastapi import FastAPI
import logfire

app = FastAPI(title="ClauseLens API")

logfire.configure()
logfire.instrument_fastapi(app)

@app.get("/health")
async def health():
    return {"status": "ok"}
