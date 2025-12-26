
# PyAutoGUI Text Spammer

## Description
A Python script that automatically types and sends a message repeatedly using the PyAutoGUI library.

## Requirements
- Python 3.x
- `pyautogui` library

## Installation
```bash
pip install pyautogui
```

## Usage
1. Run the script:
```bash
python script.py
```

2. Enter the message you want to spam when prompted
3. You have 5 seconds to switch to the target window
4. The script will type and send your message 999 times

## Code
```python
import pyautogui as pag
import time

mesaj = input("yazılacak kelimeyi giriniz : ")
time.sleep(5)

a = 1
while a < 1000:
    a += 1
    pag.write(mesaj)
    pag.press("Enter")
```

## Warning
⚠️ Use responsibly. This tool can be considered spam and may violate terms of service on messaging platforms.
