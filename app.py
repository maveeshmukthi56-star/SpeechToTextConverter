import tkinter as tk
from tkinter import filedialog
from speech_engine import recognize_speech

# Create window
root = tk.Tk()
root.title("Speech To Text Converter")
root.geometry("800x600")

# Heading
heading = tk.Label(
    root,
    text="Speech To Text Converter",
    font=("Arial", 20, "bold")
)
heading.pack(pady=10)

# Text area
text_area = tk.Text(root, font=("Arial", 12))
text_area.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

# ---------------- FUNCTIONS ----------------

import threading

def record():

    def run():
        text = recognize_speech()

        text_area.insert(tk.END, text + "\n")

    threading.Thread(target=run).start()


def save():

    content = text_area.get("1.0", tk.END)

    filename = filedialog.asksaveasfilename(
        defaultextension=".txt"
    )

    if filename:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(content)


def clear():
    text_area.delete("1.0", tk.END)

# ---------------- BUTTONS ----------------

record_button = tk.Button(
    root,
    text="Start Recording",
    command=record,
    bg="green",
    fg="white",
    width=20
)
record_button.pack(pady=5)

save_button = tk.Button(
    root,
    text="Save Text",
    command=save,
    width=20
)
save_button.pack(pady=5)

clear_button = tk.Button(
    root,
    text="Clear",
    command=clear,
    width=20
)
clear_button.pack(pady=5)

# START APPLICATION (VERY IMPORTANT)
root.mainloop()