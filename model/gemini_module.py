import google.generativeai as genai
from security import API, model_version

genai.configure(api_key=API)


def ask_gemini(prompt):
    """Sends a text prompt to the Gemini API and returns the response."""
    print(f"DEBUG: Sending prompt to Gemini: '{prompt}'")
    try:
        model = genai.GenerativeModel(model_version)
        response = model.generate_content(prompt)

        if response.candidates and response.candidates[0].content.parts:
            generated_text = response.candidates[0].content.parts[0].text
            if generated_text:
                print("Gemini returned valid text.")
                return generated_text

        print("Gemini returned no valid response.")
        return "I'm sorry, I cannot generate a response for that."

    except Exception as e:
        print(f" Gemini API error: {e}")
        return "I'm having trouble connecting to Gemini right now."
