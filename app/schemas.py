from pydantic import BaseModel

# -------------------------
# User Schemas
# -------------------------
class UserBase(BaseModel):
    name: str
    email: str

class UserCreate(UserBase):
    password: str
    skills: str
    interests: str

class UserResponse(UserBase):
    id: int
    skills: str
    interests: str

    class Config:
        from_attributes = True  # Pydantic v2 version of orm_mode


# -------------------------
# Career Schemas
# -------------------------
class CareerRequest(BaseModel):
    skills: str
    interests: str

class RecommendationResponse(BaseModel):
    id: int
    roadmap: str
    advantages: str
    disadvantages: str
    top_colleges: str

    class Config:
        from_attributes = True
