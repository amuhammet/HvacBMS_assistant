from fastapi import APIRouter

router = APIRouter(prefix="/projects", tags=["projects"])

@router.get("/")
def list_projects():
    return [{"id": 1, "name": "Ashgabat Central Hub", "site_name": "Main Plant", "location": "Ashgabat, TM"}]
