from fastapi import APIRouter
router = APIRouter(prefix="/books", tags=["Livres"])

@router.get("/")
def list_books():
    return {"message": "Books route working"}
