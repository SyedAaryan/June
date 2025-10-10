import google.generativeai as genai
from security import API, model_version  # Assuming you have a security.py file with your API key

# Configure the API key
genai.configure(api_key=API)


def ask_gemini(prompt):
    """
    Sends a text prompt to the Gemini API and returns the response.
    """
    try:
        # Use an available Gemini model
        model = genai.GenerativeModel(model_version)

        # Generate content from the prompt
        response = model.generate_content(prompt)

        # Return the generated text
        return response.text
    except Exception as e:
        print(f"An error occurred: {e}")
        return "Sorry, I can't generate a response right now."


def main():
    """
    Main function to get user input and interact with Gemini.
    """
    print("Welcome to the simple Gemini chat program.")
    print("Type 'exit' to quit.")

    while True:
        # Get input from the user
        user_input = input("You: ")

        # Check for the exit command
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break

        # Check if the input is empty
        if not user_input.strip():
            print("Please enter something to chat with Gemini.")
            continue

        # Get the response from Gemini and print it
        gemini_response = ask_gemini(user_input)
        print(f"Gemini: {gemini_response}")


if __name__ == "__main__":
    main()