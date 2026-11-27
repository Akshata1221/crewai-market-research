
import os
from dotenv import load_dotenv
from crewai import LLM

load_dotenv(override=True)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

RESEARCH_TOPIC = os.getenv(
    "RESEARCH_TOPIC",
    "Artificial Intelligence Market"
)

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing from .env")

llm = LLM(
    model=f"groq/{GROQ_MODEL}",
    api_key=GROQ_API_KEY,
    temperature=0.2
)
