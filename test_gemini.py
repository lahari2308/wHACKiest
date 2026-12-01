
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("ERROR: Gemini API key not found!")
    exit()

# Initialize Gemini
client = genai.Client(api_key=api_key)

print("Testing Gemini API...")

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Reply with exactly: Gemini is working!"
    )

    print("\nSUCCESS!")
    print("Gemini response:", response.text)

except Exception as e:
    print("\nGEMINI REQUEST FAILED")
    print("Error:", e)
