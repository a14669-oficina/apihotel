from fastapi import APIRouter

order_router = APIRouter(prefix="/orders", tags=["orders"])

@order_router.get("/")
async def ordes():
    return {"message": "You have acessed the order routes"}