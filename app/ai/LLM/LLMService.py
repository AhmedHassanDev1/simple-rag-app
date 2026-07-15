from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

LLM_API_KEY = os.getenv("LLM_API_KEY")
LLM_Client = genai.Client(api_key=LLM_API_KEY)


