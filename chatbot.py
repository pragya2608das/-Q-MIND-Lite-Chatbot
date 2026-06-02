import google.generativeai as genai
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key = st.secrets["GEMINI_API_KEY"]
)

model = genai.GenerativeModel("gemini-flash-latest")

def get_response(emotion, user_text):

    prompt = f"""
    User Emotion: {emotion}

    User Message:
    {user_text}

    Act as a supportive mental health assistant.
    Give a helpful and empathetic response.
    """

    response = model.generate_content(prompt)

    return response.text