from fastapi import FastAPI, Request, status

from app.api.reduce import router as reduce_url_router

app = FastAPI()

app.include_router(reduce_url_router, prefix="/api", tags=["URL Shortener"])

@app.get("/status")
async def get_status():
    return {"status": "ok"}