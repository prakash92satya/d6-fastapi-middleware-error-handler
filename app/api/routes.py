from fastapi import APIRouter, HTTPException
router = APIRouter()

@router.get("/")
def home():
    return {"message": "API is running "}

@router.get("/error")
def trigger_error():
    raise Exception("This is a global exception test")

@router.get("/http-error")
def http_error():
    raise HTTPException(status_code=404, detail="Item not found ‼️")