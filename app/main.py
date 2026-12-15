from fastapi import FastAPI
from app.routes.transaction_route import router as transaction_router
app = FastAPI(
    title= "Personal Spend Tracker API",
    description = "A REST API for managing income and expenses using JSON-formatted TXT storage.",
    version = "1.0.0",
)

app.include_router(transaction_router)

@app.get("/", tags=["Root"])
def root():
    return {"message": "Welcome to the Personal Expense Tracker API"}
