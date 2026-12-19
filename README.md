# Mio Bot

A Windows-based Python automation script that uses Selenium WebDriver to interact with the **Mio game in Bale Messenger** through the Bale web interface.

Mio Bot opens Bale in Google Chrome, gives the user time to sign in manually, navigates to a predefined group chat, and periodically sends the configured game message.

> **Project status:** This repository documents the current implementation. It is a small command-line automation script, not a configurable desktop application or an official Bale bot/API integration.

## Features

- Automates interaction with the Mio game in a Bale group chat.
- Uses Selenium 4 and Google Chrome.
- Opens a dedicated local Chrome profile in `bale_profile/`.
- Allows manual account sign-in in the browser.
- Waits for the target chat's message box before starting.
- Sends the message defined in the source code.
- Uses a randomized delay between 281 and 296 seconds between attempts.
- Attempts to recover from browser or automation errors by restarting the browser session.
- Can be packaged as a Windows executable with PyInstaller.

## How it currently works

1. The script creates a local Chrome profile directory named `bale_profile`.
2. Selenium launches Google Chrome using the local `chromedriver.exe` file.
3. Bale Web is opened and the user has 60 seconds to sign in manually.
4. The script navigates to the group chat URL configured in `bale_sender.py`.
5. It waits for the message input field to become available.
6. The script sends the configured message (`میو`).
7. It waits for a random interval between 281 and 296 seconds, then repeats.
8. If an exception occurs, the script attempts to close the browser and start a new session.

## Requirements

- Windows 10 or Windows 11.
- Python 3.12 (the project was tested with Python 3.12.4).
- Google Chrome installed.
- A ChromeDriver version compatible with the installed Chrome version.
- A Bale account with access to the intended group.
- Internet access.

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/Yovex-code/Mio-Bot.git
cd Mio-Bot
```

### 2. Create and activate a virtual environment

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can run the script through the virtual environment's Python executable directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Install Python dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Set up ChromeDriver

Download the ChromeDriver release compatible with your installed Google Chrome version. Extract `chromedriver.exe` and place it in the repository's root directory, next to `bale_sender.py`.

The expected layout is:

```text
Mio-Bot/
├── bale_sender.py
├── chromedriver.exe
├── requirements.txt
└── README.md
```

The current source code expects the driver at this exact relative location and filename.

## Configuration

The current version uses constants near the top of `bale_sender.py`. To change the target chat, message, or delay range, edit these values before running the script:

```python
CHAT_URL = "https://web.bale.ai/chat?uid=YOUR_GROUP_ID"
MESSAGE = "میو"

MIN_DELAY = 281
MAX_DELAY = 296
```

- `CHAT_URL`: URL of the Bale group chat to open.
- `MESSAGE`: Text sent by the script.
- `MIN_DELAY` and `MAX_DELAY`: Minimum and maximum delay in seconds between sending attempts.

Do not publish private group identifiers or other information you do not have permission to share. The current implementation does not provide an in-app settings screen or command-line options for these values.

## Run

With the virtual environment activated and `chromedriver.exe` in the project directory:

```powershell
python bale_sender.py
```

When Chrome opens, sign in to Bale manually. The script waits for 60 seconds before navigating to the configured group chat.

To stop the script, interrupt the running process from the terminal (for example, press `Ctrl+C`).

## Build a Windows executable

PyInstaller is used to package the script. Install it separately:

```powershell
python -m pip install pyinstaller==6.17.0
```

Build using the included specification file:

```powershell
pyinstaller bale_sender.spec
```

The executable is created under `dist/`. The current application still expects `chromedriver.exe` beside the executable at runtime. The ChromeDriver binary is not included in this repository; provide a compatible copy when preparing a distributable package.

## Important notes

- Mio Bot interacts with Bale Web through browser automation. It does not use an official Bale bot API.
- A user must sign in manually in the Chrome window.
- The target chat and message are fixed in the source until manually edited.
- The delay is randomized within the configured range, but this does **not** guarantee that messages will be treated as non-spam or that platform limits will not apply.
- Use the script only in groups where you have permission to post, and follow Bale's terms and applicable group rules. Avoid unwanted, excessive, or repetitive messages.
- The `bale_profile/` directory can contain browser session data. Do not share it, commit it, or upload it to GitHub.
- Browser automation may stop working if Bale Web changes its page structure or selectors.
- This project is provided as-is, without a guarantee of uninterrupted operation or compatibility with future Bale or Chrome updates.

## Technology Stack

- Python
- Selenium WebDriver
- Google Chrome
- ChromeDriver
- PyInstaller (optional, for building a Windows executable)

## License

This project is licensed under the [MIT License](LICENSE).

## Disclaimer

Mio Bot is an independent, community-developed automation project and is not affiliated with, endorsed by, or officially connected to Bale. Bale and its related names are the property of their respective owners.
