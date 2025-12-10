from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.jd_parser import parse_jd
import traceback

router = APIRouter()

class JobDescriptionRequest(BaseModel):
    jd_text: str

@router.post("/upload")
async def upload_job_description(request: JobDescriptionRequest):
    """
    Parses a Job Description and returns structured data.
    """
    print(f"Receiving JD Upload Request. Length: {len(request.jd_text)}")
    try:
        parsed_jd = parse_jd(request.jd_text)
        print(f"DEBUG: parsed_jd result: {parsed_jd}")
        
        if not parsed_jd:
             print("DEBUG: parsed_jd was empty/falsy")
             raise HTTPException(status_code=500, detail="Parser returned empty result. Check server logs.")
        return parsed_jd
    except HTTPException as he:
        raise he
    except Exception as e:
        print("CRITICAL ERROR in upload_job_description:")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Internal Error: {str(e)}")
