import tkinter as tk
from tkinter import scrolledtext
import ai

root = tk.Tk()
root.title("ASTRONOT AI")
root.geometry("520x620")
root.configure(bg="#1e1e1e")

# Top Bar
top_frame = tk.Frame(root, bg="#171717")
top_frame.pack(fill=tk.X)

header = tk.Label(
    top_frame,
    text="ASTRONOT",
    font=("Helvetica", 16, "bold"),
    bg="#171717",
    fg="#ececec",
    padx=14,
    pady=12
)
header.pack(side=tk.LEFT)

# Chat Display Box
chat_box = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Helvetica", 13),
    bg="#212121",
    fg="#ececec",
    bd=0,
    padx=14,
    pady=14,
    state=tk.DISABLED
)
chat_box.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

chat_box.tag_config("user", foreground="#60a5fa", font=("Helvetica", 13, "bold"))
chat_box.tag_config("ai", foreground="#34d399", font=("Helvetica", 13, "bold"))


def append_message(sender, message):
    chat_box.config(state=tk.NORMAL)
    tag = "user" if sender == "You" else "ai"
    chat_box.insert(tk.END, f"{sender}: ", tag)
    chat_box.insert(tk.END, f"{message}\n\n")
    chat_box.config(state=tk.DISABLED)
    chat_box.see(tk.END)


def clear_chat():
    ai.reset_memory()
    chat_box.config(state=tk.NORMAL)
    chat_box.delete("1.0", tk.END)
    chat_box.config(state=tk.DISABLED)
    append_message("ASTRONOT", "Chat cleared! What would you like to ask next?")


clear_btn = tk.Button(
    top_frame,
    text="New Chat",
    font=("Helvetica", 11),
    bg="#2f2f2f",
    fg="#ececec",
    bd=0,
    padx=10,
    pady=4,
    command=clear_chat
)
clear_btn.pack(side=tk.RIGHT, padx=14)


def send_message(event=None):
    user_text = entry.get().strip()
    if not user_text:
        return
    entry.delete(0, tk.END)
    append_message("You", user_text)

    # Call your separate ai.py file!
    reply = ai.ask(user_text)
    append_message("ASTRONOT", reply)


# Bottom Input Bar
input_frame = tk.Frame(root, bg="#1e1e1e")
input_frame.pack(fill=tk.X, padx=10, pady=(0, 12))

entry = tk.Entry(
    input_frame,
    font=("Helvetica", 13),
    bg="#2f2f2f",
    fg="#ececec",
    insertbackground="white",
    bd=0
)
entry.pack(side=tk.LEFT, expand=True, fill=tk.X, ipady=8, padx=(0, 8))
entry.bind("<Return>", send_message)
entry.focus()

send_btn = tk.Button(
    input_frame,
    text="Send",
    font=("Helvetica", 12, "bold"),
    bg="#10a37f",
    fg="white",
    bd=0,
    padx=16,
    pady=6,
    command=send_message
)
send_btn.pack(side=tk.RIGHT)

append_message("ASTRONOT", "Hello! Type a question below to get started.")
root.mainloop()
