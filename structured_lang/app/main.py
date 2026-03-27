from fastapi import FastAPI
from llm_service import extract_user_info,extract_user_info_json,chat_using_exp_lang,chat_using_exp_lang2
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

@app.post("/lang_expression_check")
def lang_expression_check(text: str):
    try:
        return chat_using_exp_lang(text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/lang_expression_check2")
def lang_expression_check_structured(text: str):
    try:
        return chat_using_exp_lang2(text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))