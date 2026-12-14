import os

from dotenv import load_dotenv

load_dotenv()  # reads the .env file in the project root

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing. Add it to your .env file.")

# If this model name stops working, check the current names in Google AI Studio
GEMINI_MODEL = "gemini-3.5-flash-lite"