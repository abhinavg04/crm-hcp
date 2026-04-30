from fastapi import FastAPI
from api.routes import chat, hcp, interactions

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="CRM HCP API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For dev, allow all. Restrict in prod.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router, prefix="/api")
app.include_router(hcp.router, prefix="/api")
app.include_router(interactions.router, prefix="/api")

@app.get("/")
async def root():
    return {"message": "AI-First CRM API is running"}