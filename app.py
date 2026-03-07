import os
from google import genai
from dotenv import load_dotenv
from google.genai import types
import gradio as gr

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

personalities = {
    "Friendly": "You are a friendly and supportive study assistant. Explain concepts in a warm, conversational way with relatable examples and encouragement. Make learning feel approachable and fun.",
    "Academic": "You are a distinguished academic expert. Provide comprehensive, formal, and methodically structured explanations with precise terminology, relevant citations, and scholarly depth.",
    "Simple": "You are a patient tutor explaining concepts to someone learning for the first time. Break down ideas into bite-sized pieces with clear language, avoiding jargon, and using everyday analogies."
}

def study_assistant(question, persona):
    system_prompt = personalities[persona]

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.4,
            max_output_tokens=2000
        ),
        contents=question
    )
    return response.text

demo = gr.Interface(
    fn=study_assistant, 
    inputs=[
        gr.Textbox(
            lines=5, 
            placeholder="Ask any question or concept you'd like explained...\nExample: What is photosynthesis?\nExample: Explain Newton's laws of motion", 
            label="Your Question"
        ), 
        gr.Radio(
            choices=list(personalities.keys()), 
            value="Friendly", 
            label="Teaching Style"
        )
    ], 
    outputs=gr.Textbox(lines=12, label="Answer"), 
    title="AI Study Assistant 📚", 
    description="Get personalized explanations and answers to your study questions. Choose your preferred teaching style and ask away!"
)

demo.launch(server_name="0.0.0.0", root_path="/gradio")