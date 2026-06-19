from fastapi import APIRouter
from app.models.schemas import PredictRequest

router = APIRouter(prefix="/predict", tags=["predict"])


@router.post("")
def predict_colleges(request: PredictRequest):
    """
    Placeholder prediction logic.
    Replace this with real lookups against your cutoffs database
    once your data pipeline (parse_josaa_pdf.py) is producing clean CSVs.
    """
    dummy_results = [
        {"college": "Example NIT", "branch": "Computer Science", "closing_rank": request.rank + 500, "probability": 82.5},
        {"college": "Example IIIT", "branch": "Electronics", "closing_rank": request.rank + 1200, "probability": 91.0},
    ]
    return {"results": dummy_results}
