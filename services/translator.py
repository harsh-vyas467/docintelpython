from langchain_google_genai import ChatGoogleGenerativeAI
from config.settings import GEMINI_API_KEY

def translate_text(text: str, target_language: str = "English") -> str:
    llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=GEMINI_API_KEY)
    prompt = f"Translate the following text to {target_language}:\n{text}"
    return llm.invoke(prompt).content
