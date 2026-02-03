# 🔐 Password Manager

A desktop password manager built with Python and Tkinter — generates secure passwords and stores credentials locally.

---

## Features

- **Password Generator:** Creates strong random passwords with letters, numbers, and symbols
- **Local Storage:** Saves credentials to JSON file for persistence
- **Search Function:** Quickly retrieve stored passwords by website
- **Clipboard Copy:** Auto-copies generated passwords for easy pasting
- **Simple GUI:** Clean Tkinter interface

---

## Screenshot

```
┌─────────────────────────────────────┐
│         Password Manager            │
├─────────────────────────────────────┤
│  Website:    [________________]     │
│  Email:      [________________]     │
│  Password:   [________] [Generate]  │
│                                     │
│         [Add] [Search]              │
└─────────────────────────────────────┘
```

---

## How It Works

1. Enter website and email/username
2. Click "Generate" for a secure password (or enter your own)
3. Click "Add" to save credentials to `data.json`
4. Use "Search" to retrieve stored passwords

---

## Tech Stack

- **Python 3**
- **Tkinter** — GUI framework
- **JSON** — Local data storage

---

## Run Locally

```bash
git clone https://github.com/umbutun/password-manager.git
cd password-manager
python main.py
```

---

## What I Learned

- File I/O with JSON for data persistence
- Exception handling for missing files/data
- Tkinter layout management (grid system)
- Working with the `pyperclip` library for clipboard operations

---

## Part Of

🐍 [100 Days of Code — Python Projects](https://github.com/umbutun/python-100-days-of-code)

---

## License

[MIT License](LICENSE)
