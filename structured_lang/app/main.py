from fastapi import FastAPI
from llm_service import extract_user_info,extract_user_info_json
from fastapi.exceptions import HTTPException

app = FastAPI()



@app.post("/get_user_info")
def get_user_info(text: str):
    try:
        return extract_user_info(text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.post("/get_user_info_json")
def get_user_info(text: str):
    try:
        return extract_user_info_json(text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))