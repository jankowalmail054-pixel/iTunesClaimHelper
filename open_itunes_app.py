"""
iTunes Claim Helper
---------------------------------
Simple desktop utility: enter an App Store app ID or link, and it opens
itms://itunes.apple.com/app/<ID> in your default system browser.

Original HTML/link concept by Far_Influence_2419.

(C) 2026 KD Dev
This application is an independent, unofficial tool and is not affiliated
with, endorsed by, or connected to Apple Inc. in any way.
"""

import tkinter as tk
from tkinter import messagebox
import webbrowser
import re

WINDOW_TITLE = "iTunes Claim Helper"
BASE_URL = "itms://itunes.apple.com/app/{}"
CREDIT_TEXT = "Original HTML by Far_Influence_2419"
COPYRIGHT_TEXT = "(C) 2026 KD Dev — not affiliated with Apple Inc."


def extract_app_id(raw: str) -> str:
    """
    Accepts either a plain app ID (e.g. 'id284882215' or '284882215')
    or a full App Store / iTunes link, e.g.:
      https://apps.apple.com/us/app/some-app-name/id284882215
      https://itunes.apple.com/app/id284882215
      itms://itunes.apple.com/app/id284882215
    Returns the extracted 'idNNNNNNNNN' style ID, or the raw
    trimmed input if no URL pattern is found.
    """
    raw = raw.strip()

    # Look for id followed by digits anywhere in the string (covers URLs)
    match = re.search(r"(id\d+)", raw)
    if match:
        return match.group(1)

    # Fallback: plain numeric ID with no "id" prefix
    match = re.search(r"^(\d+)$", raw)
    if match:
        return f"id{match.group(1)}"

    # Nothing URL-like matched, just return as typed
    return raw


def build_url(app_id: str) -> str:
    return BASE_URL.format(app_id.strip())


def open_app():
    raw_input = entry.get().strip()

    if not raw_input:
        messagebox.showwarning("Missing ID", "Please enter an app ID or link first.")
        return

    app_id = extract_app_id(raw_input)

    # Basic sanity check: iTunes app IDs are usually like "id284882215"
    # or just numeric. We don't hard-block anything else, just warn.
    if not re.match(r"^[A-Za-z0-9._-]+$", app_id):
        messagebox.showwarning(
            "Invalid ID",
            "Couldn't find a valid app ID in what you entered.\n"
            "Try pasting the full App Store link, or an ID like id284882215.",
        )
        return

    url = build_url(app_id)
    status_var.set(f"Opening: {url}")
    webbrowser.open(url)


def build_gui():
    root = tk.Tk()
    root.title(WINDOW_TITLE)
    root.geometry("480x220")
    root.resizable(False, False)

    heading = tk.Label(root, text=WINDOW_TITLE, font=("Segoe UI", 14, "bold"))
    heading.pack(pady=(20, 10))

    form_frame = tk.Frame(root)
    form_frame.pack(pady=5)

    label = tk.Label(form_frame, text="App ID or link:", font=("Segoe UI", 10))
    label.grid(row=0, column=0, padx=(0, 8))

    global entry
    entry = tk.Entry(form_frame, width=34, font=("Segoe UI", 10))
    entry.grid(row=0, column=1)
    entry.insert(0, "https://apps.apple.com/us/app/x/id284882215")  # placeholder example
    entry.focus()

    open_button = tk.Button(
        root,
        text="Open App",
        command=open_app,
        bg="#FF6F00",
        fg="white",
        font=("Segoe UI", 11, "bold"),
        padx=20,
        pady=8,
        relief="flat",
        activebackground="#e56400",
        activeforeground="white",
        cursor="hand2",
    )
    open_button.pack(pady=20)

    global status_var
    status_var = tk.StringVar(value="")
    status_label = tk.Label(
        root, textvariable=status_var, font=("Segoe UI", 8), fg="gray"
    )
    status_label.pack(side="bottom", pady=(0, 2))

    credit_label = tk.Label(
        root, text=CREDIT_TEXT, font=("Segoe UI", 8), fg="gray"
    )
    credit_label.pack(side="bottom", pady=(0, 2))

    copyright_label = tk.Label(
        root, text=COPYRIGHT_TEXT, font=("Segoe UI", 8), fg="gray"
    )
    copyright_label.pack(side="bottom", pady=(0, 8))

    root.bind("<Return>", lambda event: open_app())

    root.mainloop()


if __name__ == "__main__":
    build_gui()
