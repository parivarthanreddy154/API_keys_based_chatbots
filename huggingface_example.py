# ============================================================
# HUGGING FACE AI CHAT PROGRAM
# Description: Sends user prompts to Hugging Face API
# ============================================================

# =========================
# 1. API CONFIGURATION
# =========================

import os
from huggingface_hub import InferenceClient

# 🔹 Set Hugging Face API Token (Direct method for Colab/local)
# Replace with your actual token
os.environ["HF_TOKEN"] = "api_key"

def initialize_hf_client():
    """
    Initializes Hugging Face API client.
    """
    try:
        # Retrieve token from environment variable
        api_token = os.getenv("HF_TOKEN")

        # Validate token
        if not api_token:
            raise ValueError("API token not found. Set HF_TOKEN.")

        # Initialize Hugging Face Inference Client
        # This client is used to send requests to HF models
        client = InferenceClient(token=api_token)

        return client

    except Exception as error:
        # Handle initialization errors
        print(f"[ERROR] Initialization failed: {error}")
        return None


# =========================
# 2. QUERY FUNCTION
# =========================

def query_hf_ai(client, user_prompt):
    """
    Sends prompt to Hugging Face API and returns response.
    """
    try:
        # Validate client
        if client is None:
            return "Client not initialized."

        # Validate user input
        if not user_prompt.strip():
            return "Prompt cannot be empty."

        # Send request to Hugging Face model
        response = client.text_generation(
            model="gpt2",
            prompt=user_prompt,
            max_new_tokens=100
        )

        # Check if response is empty
        if not response:
            return "No response generated. Model may be unavailable."

        # Return generated text
        return response

    except StopIteration:
        # Handles case where model returns no tokens
        return "[ERROR] Model returned no output (StopIteration)."

    except Exception as error:
        # Handle API/network/model errors
        return f"[ERROR] Hugging Face API failed: {repr(error)}"


# =========================
# 3. MAIN EXECUTION
# =========================

def main():
    """
    Main function to run the program.
    """
    print("=== HUGGING FACE AI CHATBOT ===")

    # Initialize Hugging Face client
    client = initialize_hf_client()

    # Check initialization
    if client is None:
        print("Exiting program due to initialization failure.")
        return

    try:
        # Take user input
        user_prompt = input("Enter your prompt: ")

        # Query Hugging Face API
        response = query_hf_ai(client, user_prompt)

        # Display response
        print("\n=== AI RESPONSE ===")
        print(response)

    except KeyboardInterrupt:
        # Handle user interruption
        print("\nProgram terminated by user.")

    except Exception as error:
        # Catch unexpected errors
        print(f"[ERROR] Unexpected error: {error}")


# =========================
# ENTRY POINT
# =========================

# Ensures code runs only when executed directly
if __name__ == "__main__":
    main()