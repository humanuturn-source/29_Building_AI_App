import ollama
import os

def generate_ollama_response(model_name: str, prompt: str, host: str = "http://localhost:11434") -> None:
    """
    Connects to Ollama at the specified host and generates a response for the given prompt.

    Args:
        model_name: The name of the model to use (e.g., 'gemma4:latest').
        prompt: The prompt string to send to the model.
        host: The base URL for the Ollama server.
    """
    print(f"--- Connecting to Ollama at {host} ---")
    try:
        # Initialize the client. Ollama client can take the base URL.
        client = ollama.Client(host=host)
    except Exception as e:
        print(f"Error initializing Ollama client: {e}")
        print("Please ensure Ollama is running and accessible at the specified host.")
        return

    print(f"Generating response using model: {model_name}...")
    try:
        # Call client.generate()
        response = client.generate(
            model=model_name,
            prompt=prompt
        )

        # Print the resulting response clearly
        if 'response' in response:
            print("\n==========================================")
            print("🤖 Ollama Response:")
            print(response['response'].strip())
            print("==========================================")
        else:
            print("\n[Error] Could not find 'response' in the generated output.")

    except ollama.ResponseError as e:
        print(f"\n[Ollama Error] Failed to generate response. This usually means the model '{model_name}' is not available.")
        print(f"Details: {e}")
    except Exception as e:
        print(f"\n[Connection Error] An unexpected error occurred: {e}")


if __name__ == "__main__":
    # --- Hardcoded demonstration values ---
    MODEL_NAME = "gemma4:latest"
    SAMPLE_PROMPT = "Explain the concept of quantum entanglement in simple terms, suitable for a high school student."
    OLLAMA_HOST = "http://localhost:11434"

    print("="*50)
    print("  Ollama Client Test Script Initialized")
    print("="*50)

    # Demonstrate calling the function
    generate_ollama_response(
        model_name=MODEL_NAME,
        prompt=SAMPLE_PROMPT,
        host=OLLAMA_HOST
    )

    print("\nScript finished.")