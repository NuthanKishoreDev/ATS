from fastapi import FastAPI
from api import job_routes, candidate_routes, screening_routes
import uvicorn
import os

app = FastAPI(title="AI-Powered ATS MVP")

# Include Routers
app.include_router(job_routes.router, prefix="/job", tags=["Job"])
app.include_router(candidate_routes.router, prefix="/candidates", tags=["Candidates"])
app.include_router(screening_routes.router, prefix="/screen", tags=["Screening"])

@app.get("/")
def read_root():
    return {"message": "ATS MVP Backend is running."}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
