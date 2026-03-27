from schema import UserModel,UserModel2,ResponseModel
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
import json
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash",
    temperature=0,
    api_key= os.getenv("OPENAI_API_KEY"),
    max_output_tokens=20)

structured_llm = llm.with_structured_output(UserModel2)

llm2 = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0,
    model_kwargs={
        "response_mime_type": "application/json"
    }
)

llm3 = ChatGoogleGenerativeAI(model="gemini-2.5-flash",
    temperature=0,
    api_key= os.getenv("OPENAI_API_KEY"),
    max_output_tokens=1000)

chain_llm = llm3.with_structured_output(ResponseModel)


def extract_user_info(text: str) -> UserModel:
    return structured_llm.invoke(text)   

def extract_user_info_json(text: str) -> any:
   data = llm2.invoke(text)
   return json.loads(data.content)

def chat_using_exp_lang(text: str):
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "You are a helpful assistant."),
            ("user", "{user_query}"),
        ]
    )
    output_parser = StrOutputParser()

    result = prompt | llm | output_parser



    return result.invoke({"user_query": text})

def chat_using_exp_lang2(text: str):

    parser = JsonOutputParser(pydantic_object=ResponseModel)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant.\n{format_instructions}"),
        ("user", "{user_query}"),
    ])

    chain = prompt | llm3 | parser 

    return chain.invoke({
        "user_query": text,
        "format_instructions": parser.get_format_instructions()  
    })


    

    