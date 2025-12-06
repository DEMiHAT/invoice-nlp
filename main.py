from dotenv import load_dotenv
load_dotenv()  # MUST COME FIRST

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.invoice_router import router as invoice_router
from app.api.health_router import router as health_router

app = FastAPI(
    title="Invoice OCR + NLP API",
    version="1.0.0",
    description="Backend service for invoice extraction & processing"
)

# CORS for React
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health route
app.include_router(health_router, prefix="/api")
app.include_router(invoice_router, prefix="/api/invoice")

@app.get("/")
async def root():
    return {"message": "Invoice OCR + NLP Backend Active"}
