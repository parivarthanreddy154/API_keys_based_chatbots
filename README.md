# AI Chatbot With Api Keys

## Project Description

This project implements a multi-AI chatbot system integrating several AI providers including Groq, Google Gemini, Cohere, Hugging Face. The system allows users to input prompts and receive responses from different models.

A Streamlit-based interface is also developed to provide an interactive user experience. The project demonstrates how to work with multiple AI APIs.

## Setup Instructions
### Clone or Download

Download the project files or clone the repository.

### Install Dependencies
Using requirements.txt:
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install requests groq google-genai cohere huggingface_hub streamlit
```

### Python Version
Recommended Python version: 3.10 or above

## How to Obtain API Keys
### Groq API
Visit https://console.groq.com

### Google Gemini API
Visit https://aistudio.google.com

### Cohere API
Visit https://dashboard.cohere.com

### Hugging Face API
Visit https://huggingface.co/settings/tokens

## How to Run
### Run Python Programs
```bash
python filename.py
```

### Run Streamlit Application
```bash
streamlit run multi_api_query.py
```