import random
import subprocess
import time

from bridge import start_server, get_stable_finger_count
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


def addition_question(question_number, extra=False):

    first_number = random.randint(1, 9)
    second_number = random.randint(1, 10 - first_number)

    total = first_number + second_number

    print(f"\nQuestion {question_number}")
    speak(f"What is {first_number} plus {second_number}?")

    attempts = 0

    while attempts < 2:

        # Step 1: First number
        first = get_number("Show the first number.")

        if first != first_number:
            speak("That is not the first number. Let's try again.")
            attempts += 1
            continue

        # Step 2: Second number
        second = get_number("Now show the second number.")

        if second != second_number:
            speak("That is not the second number. Let's try again.")
            attempts += 1
            continue

        # Step 3: Final answer
        answer = get_number(
            "Now add both numbers and show me the answer."
        )

        print(f"Your answer: {answer}")

        attempts += 1

        if answer == total:
            speak(
                f"Correct! {first_number} plus "
                f"{second_number} equals {total}. Well done!"
            )
            return True

        elif attempts == 1:
            speak("Good try! Let's try the answer once more.")

        else:
            speak(f"The correct answer is {total}.")
            return False

    return False


def addition_quiz():

    speak("Welcome to AI Hand Gesture Math Learning Addition Quiz!")

    correct_answers = 0
    wrong_answers = 0

    for question in range(1, 6):

        result = addition_question(f"{question}/5")

        if result:
            correct_answers += 1
        else:
            wrong_answers += 1

    print("\n--- Quiz Result ---")

    speak(f"Correct answers: {correct_answers}")
    speak(f"Wrong answers: {wrong_answers}")

    if wrong_answers == 0:
        speak("Excellent! Quiz completed!")
        return True

    elif wrong_answers <= 2:

        speak(f"Let us try {wrong_answers} extra questions!")

        extra_wrong = 0

        for i in range(1, wrong_answers + 1):

            result = addition_question(
                f"Extra question {i}",
                extra=True
            )

            if not result:
                extra_wrong += 1

        if extra_wrong == 0:
            speak("Excellent! Quiz completed!")
            return True

        return False

    else:
        return False


if __name__ == "__main__":

    start_server()

    speak("Welcome to AI Hand Gesture Math Learning!")

    speak("Open the camera page in Chrome.")

    speak("Please keep your hands lowered to begin.")

    while get_stable_finger_count() != 0:
        time.sleep(0.1)

    while True:

        completed = addition_quiz()

        if completed:
            break

        speak("Let us go back to guided addition practice!")

        guided_practice()

        speak("Let us try the quiz again!")