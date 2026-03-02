import os
from google import genai
from dotenv import load_dotenv
from google.genai import types

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

personalities = {
    "Friendly": "You are a friendly and supportive study assistant. Explain concepts in a simple, warm, and encouraging way with easy examples.",
    "Academic": "You are an academic expert. Provide detailed, formal, and well-structured explanations with precise terminology.",
    "Simple": "You are a teacher explaining concepts to a beginner. Keep explanations short, clear, and easy to understand."
}

def study_assistant(question, personality):
  system_instruction = personalities[personality]
  response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=question, 
    config=types.GenerateContentConfig(
      system_instruction = system_instruction, 
      temperature = 0.7, 
      max_output_tokens = 1000
    )
  )
  return response.text

question = "What are LLMs?"
personality = "Friendly"

result = study_assistant(question, personality)
print(result)