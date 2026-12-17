"""Tkinter desktop interface for the chatbot. Run: python app.py."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, scrolledtext, ttk

from chatbot import ChatBot


class ChatWindow:
    """Main desktop chat window."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.bot = ChatBot()

        self.root.title("Aria - Customer Support")
        self.root.geometry("620x500")
        self.root.minsize(420, 360)

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        container = ttk.Frame(self.root, padding=12)
        container.grid(row=0, column=0, sticky="nsew")
        container.columnconfigure(0, weight=1)
        container.rowconfigure(0, weight=1)

        self.messages = scrolledtext.ScrolledText(
            container,
            wrap=tk.WORD,
            state=tk.DISABLED,
            font=("Segoe UI", 11),
        )
        self.messages.grid(row=0, column=0, columnspan=2, sticky="nsew", pady=(0, 10))
        self.messages.tag_configure("you", foreground="#2563eb")
        self.messages.tag_configure("aria", foreground="#047857")

        self.input_var = tk.StringVar()
        self.input_entry = ttk.Entry(
            container,
            textvariable=self.input_var,
            font=("Segoe UI", 11),
        )
        self.input_entry.grid(row=1, column=0, sticky="ew", padx=(0, 8))
        self.input_entry.bind("<Return>", self.send_message)

        send_button = ttk.Button(container, text="Send", command=self.send_message)
        send_button.grid(row=1, column=1)

        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.input_entry.focus_set()
        self.add_message("Aria", "Hello! How can I help you today?")

    def add_message(self, sender: str, text: str) -> None:
        """Append a message to the conversation."""
        self.messages.configure(state=tk.NORMAL)
        tag = "you" if sender == "You" else "aria"
        self.messages.insert(tk.END, f"{sender}: {text}\n\n", tag)
        self.messages.configure(state=tk.DISABLED)
        self.messages.see(tk.END)

    def send_message(self, event: tk.Event | None = None) -> None:
        """Send the current input and display the chatbot response."""
        message = self.input_var.get().strip()
        if not message:
            return

        self.input_var.set("")
        self.add_message("You", message)
        reply = self.bot.respond(message)
        self.add_message("Aria", reply.text)

        if reply.intent == "goodbye":
            self.input_entry.configure(state=tk.DISABLED)

    def close(self) -> None:
        """Save the conversation and close the application."""
        path = self.bot.save_log()
        if path:
            messagebox.showinfo("Conversation saved", f"Saved to:\n{path}")
        self.root.destroy()


def main() -> None:
    root = tk.Tk()
    ChatWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
