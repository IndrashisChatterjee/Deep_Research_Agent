
def get_gemini():
    from dotenv import load_dotenv
    load_dotenv()
    import os
    from langchain_google_genai import ChatGoogleGenerativeAI
    model = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",   # or "gemini-1.5-pro"
        temperature=0.0,
)
    return model

def get_ollama():
    from dotenv import load_dotenv
    load_dotenv()
    import os
    from langchain_ollama import ChatOllama
    return ChatOllama(
        #model='gemini-3-flash-preview',
        model='deepseek-v3.2:cloud',
        base_url="https://api.ollama.com",
        temperature=0.0,
        api_key=os.getenv("OLLAMA_API_KEY"),
        format="json"
    )
