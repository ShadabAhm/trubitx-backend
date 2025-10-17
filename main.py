from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.auth.routes import router as auth_router
from app.plans.routes import router as plan_router
from app.db import Base, engine

# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="TrubitX Backend API", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",   # React dev server
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router, prefix="/auth", tags=["Auth"])
app.include_router(plan_router, prefix="/plans", tags=["Plans"])

@app.get("/")
def root():
    return {"message": "Welcome to TrubitX Backend API!"}
