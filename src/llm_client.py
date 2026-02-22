from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
import os

def get_model():
    model = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",   # or "gemini-1.5-pro"
        temperature=0.0,
)
    return model