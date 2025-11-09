from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import schemas
from app.services.ai_service import generate_career_recommendation
from app.database import get_db

router = APIRouter(
    prefix="/career",
    tags=["Career"]
)

@router.post("/recommend")
def recommend_career(request: schemas.CareerRequest, db: Session = Depends(get_db)):
    result = generate_career_recommendation(request.skills, request.interests)
    return {"recommendation": result}
