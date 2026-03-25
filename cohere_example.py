# ============================================================
# COHERE AI CHAT PROGRAM
# Description: Sends user prompts to Cohere API and returns response
# ============================================================

# =========================
# 1. API CONFIGURATION
# =========================

import os
import cohere

# 🔹 Set API key (Direct method for Colab/local use)
# Replace with your actual Cohere API key
os.environ["COHERE_API_KEY"] = "your_api_key_here"

def initialize_cohere_client():
    """
    Initializes Cohere API client using API key.
    """
    try:
        # 🔹 Retrieve API key from environment variable
        api_key = os.getenv("COHERE_API_KEY")

        # 🔹 Check if API key exists
        if not api_key:
            raise ValueError("API key not found. Set COHERE_API_KEY.")

        # 🔹 Initialize Cohere client
        # This client will be used to send requests to Cohere API
        client = cohere.Client(api_key)

        return client

    except Exception as error:
        # 🔹 Handle initialization errors (missing key, invalid config)
        print(f"[ERROR] Initialization failed: {error}")
        return None


# =========================
# 2. QUERY FUNCTION
# =========================

def query_cohere_ai(client, user_prompt):
    """
    Sends a prompt to Cohere API and returns the response.

    Parameters:
        client (Cohere): Initialized Cohere client
        user_prompt (str): User input prompt

    Returns:
        str: AI response or error message
    """
    try:
        # 🔹 Validate client
        if client is None:
            return "Client not initialized."

        # 🔹 Validate user input
        if not user_prompt.strip():
            return "Prompt cannot be empty."

        # 🔹 Send request to Cohere Chat API
        # Using latest stable model
        response = client.chat(
            model="command-r-plus-08-2024",
            message=user_prompt
        )

        # 🔹 Check if response is valid
        if not response or not response.text:
            return "No response generated. Try again."

        # 🔹 Return AI-generated text
        return response.text

    except Exception as error:
        # 🔹 Handle API errors (network issues, invalid requests, etc.)
        return f"[ERROR] Cohere API failed: {error}"


# =========================
# 3. MAIN EXECUTION
# =========================

def main():
    """
    Main function to run the program.
    Handles user input and displays AI response.
    """
    print("=== COHERE AI CHATBOT ===")

    # 🔹 Initialize Cohere client
    client = initialize_cohere_client()

    # 🔹 Check if initialization was successful
    if client is None:
        print("Exiting program due to initialization failure.")
        return

    try:
        # 🔹 Take user input from console
        user_prompt = input("Enter your prompt: ")

        # 🔹 Send input to query function
        response = query_cohere_ai(client, user_prompt)

        # 🔹 Display AI response
        print("\n=== AI RESPONSE ===")
        print(response)

    except KeyboardInterrupt:
        # 🔹 Handle user manually stopping the program
        print("\nProgram terminated by user.")

    except Exception as error:
        # 🔹 Catch any unexpected runtime errors
        print(f"[ERROR] Unexpected error: {error}")


# =========================
# ENTRY POINT
# =========================

# 🔹 Ensures the script runs only when executed directly
if __name__ == "__main__":
    main()