import os
import random
import time

import pyautogui
import pyperclip
from openai import OpenAI


api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY environment variable is not set.")

client = OpenAI(api_key=api_key)


def is_last_message_from_sender(chat_log, sender_name):
    lines = chat_log.strip().split("\n")
    last_line = lines[-1]

    if "]" in last_line:
        content = last_line.split("]", 1)[1].strip()
        if ":" in content:
            name = content.split(":", 1)[0].strip()
            return name == sender_name

    return False


def generate_reply(user_message, system_prompt):
    response = client.responses.create(
        model="gpt-4o-mini",
        input=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ],
        max_output_tokens=100,
    )

    if response.output and len(response.output) > 0:
        content = response.output[0].content
        if content and len(content) > 0:
            return content[0].text.strip()

    return ""


pyautogui.click(1086, 1050)
time.sleep(1)

last_processed = None

while True:
    pyautogui.moveTo(721, 196)
    pyautogui.dragTo(1890, 918, duration=2.0, button="left")

    pyautogui.hotkey("ctrl", "c")
    pyautogui.click(724, 223)
    time.sleep(1)

    chat_history = pyperclip.paste()
    lines = chat_history.strip().split("\n")
    cleaned_lines = []

    for line in lines[-2:]:
        if "]" in line:
            line = line.split("]", 1)[1].strip()
        cleaned_lines.append(line)

    latest = cleaned_lines[-1]
    user_message = latest

    system_prompt = """
    You are Shreyank texting on WhatsApp.
    Reply strictly in the language of the message provided.
    Do not mix languages.
    Understand the exact meaning before replying.
    Answer appropriately to what they asked.
    Keep replies short but engaging.
    Sound friendly and slightly energetic.
    Add a natural follow-up when appropriate.
    Do not sound dry.
    Never mention AI.

    Examples of how Shreyank usually texts:
    - "haan bhai dekhta hu"
    - "arey chill yaar"
    - "kal karte hai"
    - "okiee done bhai"
    - "achha sun ek kaam tha"
    - "Mumma"
    - "Papa"
    - "Dada"
    - "main bhi mast bhai, kya chal raha?"
    - "sab sahi bhai, kya scene hai?"
    - "mast hi, tu suna kya update?"
    Match this style naturally.
    """

    if not is_last_message_from_sender(chat_history, "Shreyank Nipane"):
        if user_message != last_processed:
            reply = generate_reply(user_message, system_prompt)
            pyperclip.copy(reply)

            print("Bot Reply:", reply)

            time.sleep(random.uniform(2, 5))

            pyautogui.click(1153, 978)
            time.sleep(1)

            pyautogui.hotkey("ctrl", "v")
            time.sleep(1)

            pyautogui.press("enter")

            last_processed = user_message
            time.sleep(3)

    time.sleep(2)
