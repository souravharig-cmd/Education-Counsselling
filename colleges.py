from fastapi import APIRouter

router = APIRouter(prefix="/colleges", tags=["colleges"])


@router.get("")
def list_colleges(exam: str = "JEE", year: int = 2024):
    # TODO: Query your cutoffs table once the database is populated
    return {"exam": exam, "year": year, "colleges": []}
