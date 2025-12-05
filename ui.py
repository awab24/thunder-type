import tkinter as tk
import time
import random
from texts import texts


class ThunderTypeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Thunder Type")
        self.root.geometry("900x450")
        self.root.resizable(False, False)

        self.target_text = ""
        self.start_time = None
        self.finished = False

        self.setup_ui()
        self.new_round()

    def setup_ui(self):
        title = tk.Label(self.root, text="⚡ Thunder Type ⚡", font=("Segoe UI", 26, "bold"))
        title.pack(pady=10)

        info_frame = tk.Frame(self.root)
        info_frame.pack()

        self.wpm_lbl = tk.Label(info_frame, text="WPM: 0", font=("Segoe UI", 14))
        self.wpm_lbl.pack(side=tk.LEFT, padx=15)

        self.acc_lbl = tk.Label(info_frame, text="Accuracy: 0%", font=("Segoe UI", 14))
        self.acc_lbl.pack(side=tk.LEFT, padx=15)

        self.time_lbl = tk.Label(info_frame, text="Time: 0.0s", font=("Segoe UI", 14))
        self.time_lbl.pack(side=tk.LEFT, padx=15)

        self.txt_display = tk.Text(
            self.root, height=5, wrap="word",
            font=("Consolas", 15), padx=10, pady=10
        )
        self.txt_display.configure(state="disabled")
        self.txt_display.pack(fill="x", padx=20, pady=10)

        self.entry = tk.Text(
            self.root, height=5, wrap="word",
            font=("Consolas", 15), padx=10, pady=10
        )
        self.entry.pack(fill="x", padx=20)
        self.entry.bind("<KeyRelease>", self.on_key)

        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="New Text", font=("Segoe UI", 13),
                  command=self.new_round).pack(side=tk.LEFT, padx=10)

        tk.Button(btn_frame, text="Reset Input", font=("Segoe UI", 13),
                  command=self.reset_input).pack(side=tk.LEFT, padx=10)

        self.status = tk.Label(self.root, text="Start typing to begin!",
                               font=("Segoe UI", 12))
        self.status.pack(pady=5)

        self.txt_display.tag_configure("correct", foreground="green")
        self.txt_display.tag_configure("incorrect", foreground="red")
        self.txt_display.tag_configure("normal", foreground="black")

        self.update_timer()

    def new_round(self):
        self.target_text = random.choice(texts)
        self.start_time = None
        self.finished = False

        self.entry.delete("1.0", tk.END)
        self.wpm_lbl.config(text="WPM: 0")
        self.acc_lbl.config(text="Accuracy: 0%")
        self.time_lbl.config(text="Time: 0.0s")
        self.status.config(text="Start typing to begin!")

        self.display_target()

    def display_target(self):
        self.txt_display.config(state="normal")
        self.txt_display.delete("1.0", tk.END)
        self.txt_display.insert("1.0", self.target_text)
        self.txt_display.tag_add("normal", "1.0", tk.END)
        self.txt_display.config(state="disabled")

    def reset_input(self):
        self.entry.delete("1.0", tk.END)
        self.start_time = None
        self.finished = False
        self.wpm_lbl.config(text="WPM: 0")
        self.acc_lbl.config(text="Accuracy: 0%")
        self.time_lbl.config(text="Time: 0.0s")
        self.status.config(text="Start typing to begin!")
        self.display_target()

    def on_key(self, event):
        text = self.entry.get("1.0", tk.END).rstrip("\n")

        if self.start_time is None and len(text) > 0:
            self.start_time = time.time()
            self.status.config(text="Typing...")

        self.highlight(text)
        self.update_stats(text)

        if text == self.target_text and not self.finished:
            self.finished = True
            self.status.config(text="🔥 Finished! Press New Text to play again.")

    def highlight(self, text):
        self.txt_display.config(state="normal")
        self.txt_display.delete("1.0", tk.END)
        self.txt_display.insert("1.0", self.target_text)

        self.txt_display.tag_remove("correct", "1.0", tk.END)
        self.txt_display.tag_remove("incorrect", "1.0", tk.END)

        for i, char in enumerate(text):
            start = f"1.0+{i}c"
            end = f"1.0+{i+1}c"

            if i >= len(self.target_text):
                self.txt_display.tag_add("incorrect", start, end)
            elif char == self.target_text[i]:
                self.txt_display.tag_add("correct", start, end)
            else:
                self.txt_display.tag_add("incorrect", start, end)

        self.txt_display.config(state="disabled")

    def update_stats(self, text):
        if not self.start_time:
            return

        elapsed = time.time() - self.start_time
        chars = len(text)

        wpm = (chars / 5) / (elapsed / 60) if elapsed > 0 else 0

        correct = sum(
            text[i] == self.target_text[i]
            for i in range(min(len(text), len(self.target_text)))
        )
        accuracy = (correct / len(text)) * 100 if len(text) > 0 else 0

        self.wpm_lbl.config(text=f"WPM: {wpm:.1f}")
        self.acc_lbl.config(text=f"Accuracy: {accuracy:.1f}%")
        self.time_lbl.config(text=f"Time: {elapsed:.1f}s")

    def update_timer(self):
        if self.start_time and not self.finished:
            elapsed = time.time() - self.start_time
            self.time_lbl.config(text=f"Time: {elapsed:.1f}s")
        self.root.after(100, self.update_timer)
