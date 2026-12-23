import subprocess
import time

from bridge import start_server, get_stable_finger_count
from counting import counting_practice
from addition import addition_quiz
from guided_practice import guided_practice


def speak(message):

    print(message)

    safe_message = message.replace("'", "''")

    command = f"""
    Add-Type -AssemblyName System.Speech
    $speaker = New-Object System.Speech.Synthesis.SpeechSynthesizer
    $speaker.Rate = -2
    $speaker.Volume = 100
    $speaker.Speak('{safe_message}')
    $speaker.Dispose()
    """

    subprocess.run([
        r"C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe",
        "-NoProfile",
        "-Command",
        command
    ])


def main_menu():

    start_server()

    speak("Welcome to AI Hand Gesture Math Learning!")
    speak("Please open the camera page in Chrome.")
    speak("Please keep your hands lowered.")

    while get_stable_finger_count() != 0:
        time.sleep(0.1)

    while True:
        speak("Choose an activity to continue.")

        speak("1. Counting Practice")
        speak("2. Addition Quiz")
        speak("3. Guided Addition Practice")
        speak("4. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            counting_practice()

        elif choice == "2":

            while True:

                completed = addition_quiz()

                if completed:
                    break

                speak("Let us go back to guided addition practice!")

                guided_practice()

                speak("Let us try the quiz again!")

        elif choice == "3":

            guided_practice()

        elif choice == "4":

            speak("Thank you for learning with us!")
            break

        else:
            speak("Invalid choice! Please try again.")


if __name__ == "__main__":

    main_menu()