# ============================================================
# MULTI-AI STREAMLIT CHATBOT
# ============================================================

import streamlit as st
import os

# Import APIs
from groq import Groq
from google import genai
import cohere
from huggingface_hub import InferenceClient


# =========================
# API KEYS (SET HERE)
# =========================

GROQ_API_KEY = "groq_key"
GEMINI_API_KEY = "gemini_key"
COHERE_API_KEY = "cohere_key"
HF_API_KEY = "hf_key"


# =========================
# INITIALIZE CLIENTS
# =========================

def init_groq():
    return Groq(api_key=GROQ_API_KEY)

def init_gemini():
    return genai.Client(api_key=GEMINI_API_KEY)

def init_cohere():
    return cohere.Client(COHERE_API_KEY)

def init_hf():
    return InferenceClient(token=HF_API_KEY)


# =========================
# QUERY FUNCTIONS
# =========================

def query_groq(prompt):
    try:
        client = init_groq()
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"[ERROR] Groq: {e}"


def query_gemini(prompt):
    try:
        client = init_gemini()
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"[ERROR] Gemini: {e}"


def query_cohere(prompt):
    try:
        client = init_cohere()
        response = client.chat(
            model="command-r-plus-08-2024",
            message=prompt
        )
        return response.text
    except Exception as e:
        return f"[ERROR] Cohere: {e}"


def query_hf(prompt):
    try:
        client = init_hf()
        response = client.text_generation(
            model="gpt2",
            prompt=prompt,
            max_new_tokens=100
        )
        return response
    except Exception as e:
        return f"[ERROR] Hugging Face: {e}"


# =========================
# STREAMLIT UI
# =========================

st.set_page_config(page_title="Multi-AI Chatbot", layout="centered")

st.title("🤖 Multi-AI Chatbot")

# Dropdown
model_choice = st.selectbox(
    "Select Model",
    ["Groq", "Gemini", "Cohere", "Hugging Face"]
)

# Input
user_prompt = st.text_area("Enter your prompt")

# Button
if st.button("Generate Response"):
    if not user_prompt.strip():
        st.warning("Please enter a prompt.")
    else:
        with st.spinner("Generating..."):

            if model_choice == "Groq":
                output = query_groq(user_prompt)

            elif model_choice == "Gemini":
                output = query_gemini(user_prompt)

            elif model_choice == "Cohere":
                output = query_cohere(user_prompt)

            elif model_choice == "Hugging Face":
                output = query_hf(user_prompt)

            else:
                output = "Invalid selection"

        st.subheader("Response:")
        st.write(output)