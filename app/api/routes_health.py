from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
def health_check():
    return {"status": "MemePulse backend is running ✅"}