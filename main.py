from fastapi import FastAPI

app = FastAPI(title="Banking API DevOps Project")

@app.get("/")
def home():
    return{
        "message":"Welcome to Banking API",
        "status":"success"
    }
    
@app.get("/accounts/{account_id}")
def get_account(account_id: int):
    return{
        "account_id": account_id,
        "account_holder":"Demo User",
        "balance": 500000,
        "currency":"INR"
    }
    
    
@app.get("/health")
def health_check():
    return{
        "status": "UP"
    }
    
@app.get("/version")
def get_version():
    return {
        "application": "Banking API",
        "version": "2.0.0",
        "status": "running"
    }