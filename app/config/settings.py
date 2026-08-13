import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "llama-3.3-70b-versatile")
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.8"))

if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY is not configured. Add it to your .env file.")
