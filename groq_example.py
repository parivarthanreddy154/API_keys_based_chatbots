# ============================================================
# GROQ API CHAT PROGRAM
# Description: Sends user prompts to Groq API and returns AI response
# ============================================================

# =========================
# 1. API CONFIGURATION
# =========================

import os
from groq import Groq  # Groq official Python client

def initialize_groq_client():
    """
    Initializes and returns the Groq API client.
    Handles missing API key errors.
    """
    try:
        # Set API key from environment variable (ensure it's set in this context)
        os.environ["GROQ_API_KEY"] = "API_KEY"
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("API key not found. Please set GROQ_API_KEY environment variable.")

        # Initialize client
        client = Groq(api_key=api_key)
        return client

    except Exception as error:
        print(f"[ERROR] Failed to initialize Groq client: {error}")
        return None


# =========================
# 2. QUERY FUNCTION
# =========================

def query_groq_ai(client, user_prompt):
    """
    Sends a prompt to Groq API and returns the response.

    Parameters:
        client (Groq): Initialized Groq client
        user_prompt (str): User input prompt

    Returns:
        str: AI response or error message
    """
    try:
        # Validate inputs
        if client is None:
            return "Client is not initialized."

        if not user_prompt.strip():
            return "Prompt cannot be empty."

        # Send request to Groq API
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # Updated model name to a currently supported model
            messages=[
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=500
        )

        # Extract response text
        ai_reply = response.choices[0].message.content
        return ai_reply

    except Exception as error:
        return f"[ERROR] Failed to get response from Groq API: {error}"


# =========================
# 3. MAIN EXECUTION
# =========================

def main():
    """
    Main function to run the program.
    Handles user input and displays AI response.-
    """
    print("=== GROQ AI CHATBOT ===")

    # Initialize client
    groq_client = initialize_groq_client()

    if groq_client is None:
        print("Exiting program due to initialization failure.")
        return

    try:
        # Get user input
        user_prompt = input("Enter your prompt: ")

        # Query AI
        response = query_groq_ai(groq_client, user_prompt)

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