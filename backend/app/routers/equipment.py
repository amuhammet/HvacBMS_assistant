from fastapi import APIRouter

router = APIRouter(prefix="/equipment", tags=["equipment"])

@router.get("/")
def list_equipment():
    return []
