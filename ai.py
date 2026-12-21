import os
import sys
import json
import re
import difflib
import random

if getattr(sys, "frozen", False):
    BASE_DIR = sys._MEIPASS
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "brain.json"), "r", encoding="utf-8") as f:
    brain = json.load(f)

STOP_WORDS = {"a", "an", "the", "is", "in", "of", "to", "i", "do", "how", "what", "tell", "me", "about"}

known_words = set()
for key in brain:
    known_words.update(re.findall(r"\w+", key.lower()))

last_topic = None


def reset_memory():
    global last_topic
    last_topic = None


def ask(raw_q):
    global last_topic
    q = raw_q.lower().strip()
    without_end = q.rstrip(".!?").strip()

    if re.search(r"[.!?]", without_end):
        return "Please ask only one sentence at a time!"

    raw_tokens = re.findall(r"\w+", without_end)
    tokens = []
    for word in raw_tokens:
        if word in known_words or len(word) <= 2:
            tokens.append(word)
        else:
            close = difflib.get_close_matches(word, known_words, n=1, cutoff=0.75)
            tokens.append(close[0] if close else word)

    blocked = {"67"} if "what" in tokens else set()
    clean_text = " ".join(tokens)

    for topic in ["tkinter", "earth", "67"]:
        if topic in tokens:
            last_topic = topic
            break

    if last_topic and last_topic not in tokens and len(tokens) <= 4:
        tokens.append(last_topic)
        clean_text = " ".join(tokens)

    best_answer = None
    if clean_text in brain and clean_text not in blocked:
        best_answer = brain[clean_text]
    else:
        user_important = set(tokens) - STOP_WORDS
        best_score = 0

        for key in brain:
            if key in blocked:
                continue
            key_words = set(re.findall(r"\w+", key.lower()))
            overlap = len(user_important & (key_words - STOP_WORDS))

            if "what" in tokens and "what" in key_words:
                overlap += 0.5

            if overlap > best_score:
                best_score = overlap
                best_answer = brain[key]

        if best_score < 1:
            best_answer = None

    if best_answer:
        intro = random.choice(["Here's how that works: ", "Sure! ", "Good question — ", ""]) if len(best_answer) > 45 else ""
        return f"{intro}{best_answer}"

    return "I don't know about that yet!"
