from schema import UserModel,UserModel2
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
import json

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash",
    temperature=0,
    api_key= os.getenv("OPENAI_API_KEY"))

structured_llm = llm.with_structured_output(UserModel2)

llm2 = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0,
    model_kwargs={
        "response_mime_type": "application/json"
    }
)


def extract_user_info(text: str) -> UserModel:
    return structured_llm.invoke(text)   

def extract_user_info_json(text: str) -> any:
   data = llm2.invoke(text)
   return json.loads(data.content)