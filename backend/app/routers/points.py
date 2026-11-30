from fastapi import APIRouter

router = APIRouter(prefix="/points", tags=["points"])

@router.get("/")
def list_points():
    return []
