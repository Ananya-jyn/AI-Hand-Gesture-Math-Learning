
import random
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

    speak("Please lower your hands.")

    while True:
        answer = get_stable_finger_count()

        if answer == 0:
            return

        time.sleep(0.1)


def get_number(message):

    speak(message)
    speak("Show your fingers now.")

    answer = wait_for_hand()

    print(f"Detected fingers: {answer}")

    wait_for_hand_down()

    return answer


def guided_practice():

    speak("Welcome to Guided Addition Practice!")
    speak("Let us learn addition step by step!")

    for question in range(1, 6):

        first_number = random.randint(1, 4)
        second_number = random.randint(1, 5 - first_number)

        total = first_number + second_number

        print(f"\nPractice Question {question}/5")

        speak(f"What is {first_number} plus {second_number}?")

        # Step 1: Show first number
        while True:

            first = get_number(
                f"Step 1. Show {first_number}."
            )

            if first == first_number:
                speak("Correct! Well done!")
                break

            speak("Let's count again!")

        # Step 2: Show second number
        while True:

            second = get_number(
                f"Step 2. Show {second_number} more."
            )

            if second == second_number:
                speak("Great! Now let's find the answer.")
                break

            speak("Let's try the second number again!")

        # Step 3: Show final answer
        while True:

            answer = get_number(
                "Step 3. Add both numbers and show the answer."
            )

            if answer == total:

                speak(
                    f"Excellent! {first_number} plus "
                    f"{second_number} equals {total}."
                )

                break

            speak("Not quite! Let's count both numbers again.")

    speak("Guided practice completed!")
    speak("You are ready to try the quiz again!")


if __name__ == "__main__":
    guided_practice()
