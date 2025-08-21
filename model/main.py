import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import google.generativeai as genai
from security import API, model_version

# Configure the Gemini API with your API key
genai.configure(api_key=API)


# The engine is no longer global, it's now created inside the speak function.


def speak(text):
    """Converts text to speech using a fresh engine instance."""
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


def listen():
    """Listens for a command and converts it to text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except sr.WaitTimeoutError:
            print("Listening timed out.")
            return ""

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Network error.")
        return ""


def ask_gemini(prompt):
    """Sends a text prompt to the Gemini API and returns the response."""
    print(f"DEBUG: Sending prompt to Gemini: '{prompt}'")
    try:
        model = genai.GenerativeModel(model_version)
        response = model.generate_content(prompt)

        if response.candidates:
            if response.candidates[0].content.parts:
                generated_text = response.candidates[0].content.parts[0].text
                if generated_text:
                    print(f"DEBUG: Gemini returned valid text.")
                    return generated_text
                else:
                    print("DEBUG: Gemini returned a response object with empty text.")
                    return "I didn't receive a valid text response for that."
            else:
                print("DEBUG: Gemini returned a response without content parts.")
                return "I'm having trouble with that request."
        else:
            print("DEBUG: Gemini returned no candidates.")
            if response.prompt_feedback:
                print("DEBUG: Prompt was blocked by safety filters.")
                for safety_rating in response.prompt_feedback.safety_ratings:
                    print(f"DEBUG: Safety Category: {safety_rating.category}, Probability: {safety_rating.probability}")
            return "I'm sorry, I cannot generate a response for that."

    except Exception as e:
        print(f"DEBUG: An error occurred with the Gemini API: {e}")
        return "I'm having trouble connecting to Gemini right now."


while True:
    command = listen()

    if not command:
        continue

    if "Hey June" in command:
        speak("What can i do for you today")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "open pycharm" in command:
        speak("Opening PyCharm")
        os.startfile(r"C:\Program Files\JetBrains\PyCharm\bin\pycharm64.exe")

    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        break

    else:
        speak("Thinking...")
        gemini_response = ask_gemini(command)
        print(f"DEBUG: The final response to be spoken is: '{gemini_response}'")
        speak(gemini_response)
