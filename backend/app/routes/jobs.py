from fastapi import APIRouter
router = APIRouter()

@router.get("/jobs")
def get_jobs():
     return [
        {"id": 1, "title": "Clerk"},
        {"id": 2, "title": "Engineer"},
        {"id": 3, "title": "Teacher"},
    ]