from speech_module import listen, speak
from gemini_module import ask_gemini
from task_module import handle_task


def main():
    speak("Hey! I'm June, your AI assistant. How can I help you today?")

    while True:
        command = listen()
        if not command:
            continue

        if "hey june" in command:
            speak("What can I do for you today?")
            continue

        task_result = handle_task(command)
        if task_result == "exit":
            break
        elif task_result:
            continue

        # Default: ask Gemini
        speak("Thinking...")
        response = ask_gemini(command)
        print(f"DEBUG: The final response to be spoken is: '{response}'")
        speak(response)


if __name__ == "__main__":
    main()
