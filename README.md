# Vigenere Cipher

Desktop app that encodes and decodes text with the Vigenère cipher.

Enter the text and the key, then use **Encode** to encrypt or **Decode** to
decrypt. Results are appended to the output area, which keeps the most
recent lines.

## Requirements

- Windows (the app uses `windll`/`DwmSetWindowAttribute` for the window
  styling and `cipher.ico` for the window icon)
- Python 3 (no third-party dependencies)

## Run

```sh
python main.py
```

## Build

A PyInstaller spec (`vigenere.spec`) is included for building a standalone
executable:

```sh
pyinstaller vigenere.spec
```
