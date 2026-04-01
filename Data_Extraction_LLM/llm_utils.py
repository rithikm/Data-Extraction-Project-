import os
from langchain_google_genai import ChatGoogleGenerativeAI
from schema import PersonDetails
from prompts import prompt_template

def load_llm():
    api_key = os.getenv("MY_API_KEY")  # loaded from .env by app.py
    if not api_key:
        raise ValueError("Google API key not found. Please set MY_API_KEY in your .env file.")
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=api_key,
        temperature=0.6
    )

def extract_person_details(text: str):
    llm = load_llm()
    structured_llm = llm.with_structured_output(schema=PersonDetails)
    prompt = prompt_template.invoke({"text": text})
    return structured_llm.invoke(prompt)
