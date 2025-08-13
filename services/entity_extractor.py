from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
from config.settings import GEMINI_API_KEY

def extract_entities(text: str):
    llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=GEMINI_API_KEY)
    prompt = ChatPromptTemplate.from_template("""
    Extract all named entities (persons, organizations, locations, dates, numbers) 
    from the following text and return as JSON array with keys: name, type, value.
    {text}
    """)
    chain = prompt | llm
    response = chain.invoke({"text": text})
    return response.content
