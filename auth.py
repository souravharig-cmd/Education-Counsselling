from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register")
def register():
    # TODO: Connect to Firebase Auth (or your chosen provider)
    return {"message": "register endpoint placeholder"}


@router.post("/login")
def login():
    # TODO: Connect to Firebase Auth (or your chosen provider)
    return {"message": "login endpoint placeholder"}
