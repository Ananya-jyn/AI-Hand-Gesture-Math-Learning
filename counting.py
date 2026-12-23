import subprocess
import time

from bridge import get_stable_finger_count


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


def wait_for_hand():

    while True:

        answer = get_stable_finger_count()

        if answer is not None and answer > 0:
            return answer

        time.sleep(0.1)


def wait_for_hand_down():

    speak("Please lower your hands before the next question.")

    while True:

        answer = get_stable_finger_count()

        if answer == 0:
            return

        time.sleep(0.1)


def counting_practice():

    correct_answers = 0
    wrong_answers = 0

    speak("Welcome to AI Hand Gesture Math Learning!")
    speak("Let's learn counting together.")

    speak("Please keep your hands lowered to begin.")

    while get_stable_finger_count() != 0:
        time.sleep(0.1)

    for number in range(1, 11):

        speak(f"Show me number {number}.")

        attempts = 0

        while attempts < 2:

            speak("Show your fingers now.")

            answer = wait_for_hand()

            print(f"Detected fingers: {answer}")

            attempts += 1

            if answer == number:

                speak("Correct! Well done!")

                correct_answers += 1

                wait_for_hand_down()

                break

            elif attempts == 1:

                speak("Good try! Please try once more.")

                wait_for_hand_down()

            else:

                speak(f"The correct number is {number}.")

                wrong_answers += 1

                wait_for_hand_down()

    print("\n--- Counting Result ---")

    speak(f"Your score is {correct_answers} out of 10.")
    speak(f"Wrong answers: {wrong_answers}")

    if correct_answers == 10:

        speak("Excellent! You got every number correct!")

    else:

        speak("Good effort! Keep practicing!")

    speak("You completed counting from 1 to 10!")


if __name__ == "__main__":

    from bridge import start_server

    start_server()
    counting_practice()