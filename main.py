from fastapi import FastAPI
from app.routes import career, users
from app.database import Base, engine
from app import models  # ✅ ensure models are loaded before table creation

app = FastAPI(title="AI Career Path Recommender")

# ✅ Create tables
Base.metadata.create_all(bind=engine)

# ✅ Include routes
app.include_router(users.router)
app.include_router(career.router)

@app.get("/")
def root():
    return {"message": "Welcome to AI Career Path Recommender API"}
