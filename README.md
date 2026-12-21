<p align="center">
  <img src="logo.png" alt="ASTRONOT Logo" width="160" />
</p>

<h1 align="center">ASTRONOT</h1>

<p align="center">
  <strong>Coded in Python for Python — a lightweight, offline AI assistant for developers.</strong>
</p>

---

## About
Hi! I am the creator of **ASTRONOT**. I am 10 years old and wanted to build my own fast, lightweight AI assistant from scratch in Python—so here it is!

ASTRONOT runs 100% locally using Python's built-in libraries (`json`, `re`, `difflib`, `random`, and `tkinter`) with zero heavy dependencies or internet connection required.

### Features
* **Smart Keyword Matching:** Scores your questions against a structured `brain.json` knowledge base.
* **Automatic Typo Fixing:** Uses `difflib` fuzzy matching so small spelling mistakes still find the right answer.
* **Context Memory:** Remembers the topic you are talking about for natural follow-up questions.
* **Desktop GUI & CLI:** Run it as a dark-mode Tkinter desktop app on Mac or straight from your terminal.

---

## Download for Mac (`.dmg`)
1. Go to the **[Releases](https://github.com)** page on the right side of this repository and download **`ASTRONOT.dmg`**.
2. Double-click **`ASTRONOT.dmg`** and drag **ASTRONOT** into your **Applications** folder.
3. **First-time launch (macOS Security):**
   * Because this app is indie-built without a paid Apple Developer certificate, macOS will show an *"ASTRONOT Not Opened"* warning the first time.
   * Click **Done** (do **not** click *Move to Trash*).
   * Open **System Settings → Privacy & Security**, scroll down to **Security**, and click **Open Anyway** next to *"ASTRONOT was blocked"*.

---

## Run from Python Source
If you want to inspect the code, add new Q&A pairs to `brain.json`, or run it on Windows/Linux/Mac:

1. Download or clone this repository:
   ```bash
   git clone https://github.com
   cd Astronot
