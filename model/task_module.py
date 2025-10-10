import webbrowser
import os
from speech_module import speak


def handle_task(command):
    """Executes predefined tasks based on command."""
    if "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")
        return True

    elif "open pycharm" in command:
        speak("Opening PyCharm")
        os.startfile(r"D:\Applications\Pycharm\Application\PyCharm 2024.2\bin\pycharm64.exe")
        return True

    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        return "exit"

    return False
