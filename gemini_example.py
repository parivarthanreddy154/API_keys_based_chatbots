# ============================================================
# GOOGLE GEMINI AI CHAT PROGRAM
# Description: Sends user prompts to Gemini API and returns AI response
# ============================================================

# =========================
# 1. API CONFIGURATION
# =========================

import os
from google import genai

def initialize_gemini_client():
    """
    Initializes Gemini API client using API key.
    """
    try:
        # Set API key (Direct method for reliability in Colab)
        api_key = "api_key"

        if not api_key:
            raise ValueError("API key not found. Set GEMINI_API_KEY.")

        # Initialize Gemini client
        client = genai.Client(api_key=api_key)

        return client

    except Exception as error:
        print(f"[ERROR] Initialization failed: {error}")
        return None


# =========================
# 2. QUERY FUNCTION
# =========================

def query_gemini_ai(client, user_prompt):
    """
    Sends a prompt to Gemini API and returns the response.

    Parameters:
        client: Initialized Gemini client
        user_prompt (str): User input prompt

    Returns:
        str: AI response or error message
    """
    try:
        # Validate inputs
        if client is None:
            return "Client not initialized."

        if not user_prompt.strip():
            return "Prompt cannot be empty."

        # Send request to Gemini API
        response = client.models.generate_content(
            model="gemini-2.0-flash",  # Fast and recommended model
            contents=user_prompt
        )

        # Handle empty responses
        if not response or not response.text:
            return "No response generated. Try again."

        return response.text

    except Exception as error:
        return f"[ERROR] Gemini API failed: {error}"


# =========================
# 3. MAIN EXECUTION
# =========================

def main():
    """
    Main function to run the program.
    Handles user input and displays AI response.
    """
    print("=== GEMINI AI CHATBOT ===")

    # Initialize client
    gemini_client = initialize_gemini_client()

    if gemini_client is None:
        print("Exiting program due to initialization failure.")
        return

    try:
        # Get user input
        user_prompt = input("Enter your prompt: ")

        # Query AI
        response = query_gemini_ai(gemini_client, user_prompt)

        # Display response
        print("\n=== AI RESPONSE ===")
        print(response)

    except KeyboardInterrupt:
        print("\nProgram terminated by user.")

    except Exception as error:
        print(f"[ERROR] Unexpected error: {error}")


# =========================
# ENTRY POINT
# =========================

if __name__ == "__main__":
    main()