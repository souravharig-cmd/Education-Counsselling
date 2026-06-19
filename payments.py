from fastapi import APIRouter

router = APIRouter(prefix="/payments", tags=["payments"])


@router.post("/create-order")
def create_order():
    # TODO: Integrate Razorpay order creation here
    return {"message": "create-order endpoint placeholder"}


@router.post("/verify")
def verify_payment():
    # TODO: Verify Razorpay webhook signature here
    return {"message": "verify endpoint placeholder"}
