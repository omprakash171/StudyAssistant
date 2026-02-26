from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


def study_assistant(user_input):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_input
    )
    return response


output = study_assistant("Explain Generative AI")
print(output.text)
