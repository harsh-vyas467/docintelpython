import os

# Load from env vars for security
# Gemini API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyDqeeXCZgs1YdxVs4dUiFAGqhpgZvz6dA4")


# Translation toggle
TRANSLATE_TO_ENGLISH = True  # set False to keep original language


# PostgreSQL connection
POSTGRESQL_URL = os.getenv(
    "POSTGRESQL_URL",
    "postgresql+psycopg2://postgres:super@localhost:5432/docintel"
)