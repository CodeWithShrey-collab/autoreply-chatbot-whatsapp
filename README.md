# AutoReply WhatsApp Bot

An automation-based Python bot that reads the latest WhatsApp chat message from your screen, generates a short reply with OpenAI, and pastes the response back into the chat.


## What This Project Does

- Uses `pyautogui` to control mouse and keyboard actions.
- Copies visible WhatsApp chat text from the desktop.
- Detects whether the latest message came from you or the other person.
- Sends the newest incoming message to OpenAI for a short reply.
- Pastes and sends the generated response automatically.
- Avoids replying twice to the same message during the same run.

## Project Files

- `program.py` - main bot script
- `get_cursor.py` - helper script to print current mouse coordinates
- `requirements.txt` - Python dependencies

## Requirements

- Python 3.10+
- WhatsApp Desktop or WhatsApp Web opened on screen
- An OpenAI API key
- A stable screen layout, because the script depends on fixed mouse coordinates

## Installation

```bash
pip install -r requirements.txt
```

Set your OpenAI API key before running the bot.

PowerShell:

```powershell
$env:OPENAI_API_KEY="your_api_key_here"
```

Command Prompt:

```cmd
set OPENAI_API_KEY=your_api_key_here
```

## How To Use

1. Open WhatsApp on your desktop and keep the target chat visible.
2. If needed, run `python get_cursor.py` to inspect screen coordinates for your system.
3. Update the hardcoded cursor positions in `program.py` so they match your screen layout.
4. Set `OPENAI_API_KEY`.
5. Run:

```bash
python program.py
```

The bot will then:

- select the visible chat area
- copy the most recent chat text
- generate a reply in the same language
- paste the reply into the message box
- press Enter to send it

## Current Behavior Notes

- The bot is tailored to a WhatsApp-style chat layout.
- It currently checks the sender name `Shreyank Nipane` to avoid replying to your own messages.
- It only looks at the latest visible portion of the chat that gets copied from the screen.
- It relies on fixed X/Y positions, so different resolutions or window placements will require manual adjustment.

## Customization

You will likely want to update these parts in `program.py`:

- screen coordinates used by `pyautogui.click`, `moveTo`, and `dragTo`
- the sender name used in `is_last_message_from_sender(...)`
- the system prompt for reply tone and style
- the OpenAI model name and token limit

## Safety And Limitations

- This script can send messages automatically, so test carefully with a non-critical chat first.
- UI automation is brittle and may break if the window moves, the screen scale changes, or the UI layout changes.
- Running this on a personal account may create unwanted or inaccurate replies.
- Do not commit real API keys to the repository.

## Suggested Next Improvements

- Move screen coordinates into a config file
- Add hotkeys to start and stop the bot safely
- Add logging for copied messages and sent replies
- Add error handling when chat text cannot be parsed
- Add support for multiple contacts or smarter chat targeting
- Use a `.env` loader such as `python-dotenv`

## Disclaimer

This project is for learning and personal automation use. Make sure your use respects platform rules, privacy, and consent.
