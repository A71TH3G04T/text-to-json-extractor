import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types


# ---------- SETUP ----------
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY missing - is .env a FILE in this folder?")

client = genai.Client(api_key=api_key)
MODEL = "gemini-3.6-flash"


# ---------- THE SHAPE WE WANT BACK ----------
person_schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "age": {"type": "integer"},
        "city": {"type": "string"},
        "skills": {
            "type": "array",
            "items": {"type": "string"},
        },
        "years_experience": {"type": "integer"},
        "email": {"type": "string"},
    },
    "required": ["name", "city", "skills"],
}


# ---------- MESSY TEXT IN, CLEAN DICT OUT ----------
def extract(text):
    """Turn messy text about a person into a structured dict."""
    response = client.models.generate_content(
        model=MODEL,
        contents=f"Extract the person's details from this text:\n\n{text}",
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=person_schema,
        ),
    )
    return json.loads(response.text)


# ---------- THE CHAT LOOP ----------
if __name__ == "__main__":
    print("Paste text about a person and press Enter.")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("Text: ")

        if user_input.strip().lower() == "exit":
            print("Bye Ali.")
            break

        if not user_input.strip():
            continue

        try:
            data = extract(user_input)

            print()
            print(json.dumps(data, indent=2, ensure_ascii=False))
            print()


        except Exception as error:
            print("Failed:", type(error).__name__, "-", error, "\n")
