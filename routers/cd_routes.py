from fastapi import APIRouter
router = APIRouter(prefix="/cds", tags=["CDs"])

@router.get("/")
def list_cds():
    return {"message": "CDs route working"}
