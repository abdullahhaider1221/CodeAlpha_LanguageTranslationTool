import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
import pyttsx3
import threading

# ─── Language list ────────────────────────────────────────────────────────────
LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Urdu": "ur",
    "Arabic": "ar",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Hindi": "hi",
    "Turkish": "tr",
    "Russian": "ru",
    "Italian": "it",
    "Portuguese": "pt",
    "Korean": "ko",
    "Dutch": "nl",
}

# ─── TTS engine ───────────────────────────────────────────────────────────────
# FIX: pyttsx3 engine must be created INSIDE the thread to avoid crashes
# on Windows/Linux. Never share engine across threads.

def speak(text):
    def _speak():
        try:
            engine = pyttsx3.init()
            engine.setProperty("rate", 150)   # speaking speed
            engine.say(text)
            engine.runAndWait()
            engine.stop()
        except Exception as e:
            print(f"[TTS Error] {e}")
    threading.Thread(target=_speak, daemon=True).start()


# ─── Translation logic ────────────────────────────────────────────────────────
def translate_text():
    src_text = input_box.get("1.0", tk.END).strip()
    if not src_text:
        messagebox.showwarning("Empty Input", "Please enter some text to translate.")
        return

    src_lang = LANGUAGES[src_var.get()]
    tgt_lang = LANGUAGES[tgt_var.get()]

    if src_lang == tgt_lang and src_lang != "auto":
        messagebox.showinfo("Same Language", "Source and target languages are the same.")
        return

    try:
        # IMPROVEMENT: Show loading state while translating
        status_label.config(text="⏳ Translating...", fg="#f39c12")
        root.update_idletasks()

        translated = GoogleTranslator(source=src_lang, target=tgt_lang).translate(src_text)
        output_box.config(state="normal")
        output_box.delete("1.0", tk.END)
        output_box.insert(tk.END, translated)
        output_box.config(state="disabled")
        status_label.config(text="✅ Translation successful!", fg="#2ecc71")
    except Exception as e:
        messagebox.showerror("Translation Error", str(e))
        status_label.config(text="❌ Translation failed.", fg="#e74c3c")


def copy_translation():
    text = output_box.get("1.0", tk.END).strip()
    if text:
        root.clipboard_clear()
        root.clipboard_append(text)
        status_label.config(text="📋 Copied to clipboard!", fg="#3498db")


def speak_translation():
    text = output_box.get("1.0", tk.END).strip()
    if text:
        speak(text)
        status_label.config(text="🔊 Speaking...", fg="#9b59b6")


def clear_all():
    input_box.delete("1.0", tk.END)
    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.config(state="disabled")
    status_label.config(text="", fg="#7f8c8d")


def swap_languages():
    """IMPROVEMENT: Swap source and target languages instantly."""
    src = src_var.get()
    tgt = tgt_var.get()
    if src == "Auto Detect":
        return
    src_var.set(tgt)
    tgt_var.set(src)
    # Also swap text boxes content
    src_text = input_box.get("1.0", tk.END).strip()
    tgt_text = output_box.get("1.0", tk.END).strip()
    input_box.delete("1.0", tk.END)
    input_box.insert(tk.END, tgt_text)
    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, src_text)
    output_box.config(state="disabled")


# ─── GUI Setup ────────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("🌍 Language Translation Tool — CodeAlpha")
root.geometry("800x580")
root.resizable(False, False)
root.configure(bg="#1a1a2e")

# Fonts
FONT_TITLE = ("Segoe UI", 18, "bold")
FONT_LABEL = ("Segoe UI", 11, "bold")
FONT_TEXT  = ("Segoe UI", 11)
FONT_BTN   = ("Segoe UI", 10, "bold")

# ── Title ─────────────────────────────────────────────────────────────────────
title_frame = tk.Frame(root, bg="#16213e", pady=12)
title_frame.pack(fill="x")
tk.Label(title_frame, text="🌍 Language Translation Tool",
         font=FONT_TITLE, bg="#16213e", fg="#e94560").pack()
tk.Label(title_frame, text="CodeAlpha AI Internship — Task 1",
         font=("Segoe UI", 9), bg="#16213e", fg="#a0a0b0").pack()

# ── Language selectors ────────────────────────────────────────────────────────
lang_frame = tk.Frame(root, bg="#1a1a2e", pady=10)
lang_frame.pack(fill="x", padx=30)

tk.Label(lang_frame, text="Source Language:", font=FONT_LABEL,
         bg="#1a1a2e", fg="#c0c0d0").grid(row=0, column=0, sticky="w")
src_var = tk.StringVar(value="Auto Detect")
src_dd = ttk.Combobox(lang_frame, textvariable=src_var,
                      values=list(LANGUAGES.keys()), state="readonly",
                      width=22, font=FONT_TEXT)
src_dd.grid(row=0, column=1, padx=(8, 40))

tk.Label(lang_frame, text="Target Language:", font=FONT_LABEL,
         bg="#1a1a2e", fg="#c0c0d0").grid(row=0, column=2, sticky="w")
tgt_var = tk.StringVar(value="Urdu")
tgt_dd = ttk.Combobox(lang_frame, textvariable=tgt_var,
                      values=list(LANGUAGES.keys()), state="readonly",
                      width=22, font=FONT_TEXT)
tgt_dd.grid(row=0, column=3, padx=8)

# IMPROVEMENT: Swap languages button
tk.Button(lang_frame, text="⇄", command=swap_languages,
          font=("Segoe UI", 13, "bold"), bg="#e94560", fg="white",
          relief="flat", padx=8, pady=2, cursor="hand2").grid(row=0, column=4, padx=(10, 0))

# ── Text areas ────────────────────────────────────────────────────────────────
areas_frame = tk.Frame(root, bg="#1a1a2e")
areas_frame.pack(fill="both", expand=True, padx=30, pady=(0, 8))

# Input
in_frame = tk.Frame(areas_frame, bg="#1a1a2e")
in_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))
tk.Label(in_frame, text="Enter Text:", font=FONT_LABEL,
         bg="#1a1a2e", fg="#e0e0f0").pack(anchor="w")
input_box = tk.Text(in_frame, height=10, font=FONT_TEXT,
                    bg="#0f3460", fg="#e0e0f0", insertbackground="white",
                    relief="flat", padx=10, pady=8, wrap="word",
                    borderwidth=2, highlightthickness=1,
                    highlightcolor="#e94560", highlightbackground="#334")
input_box.pack(fill="both", expand=True)

# Output
out_frame = tk.Frame(areas_frame, bg="#1a1a2e")
out_frame.pack(side="right", fill="both", expand=True)
tk.Label(out_frame, text="Translated Text:", font=FONT_LABEL,
         bg="#1a1a2e", fg="#e0e0f0").pack(anchor="w")
output_box = tk.Text(out_frame, height=10, font=FONT_TEXT,
                     bg="#0f3460", fg="#2ecc71", relief="flat",
                     padx=10, pady=8, wrap="word", state="disabled",
                     borderwidth=2, highlightthickness=1,
                     highlightcolor="#2ecc71", highlightbackground="#334")
output_box.pack(fill="both", expand=True)

# ── Buttons ───────────────────────────────────────────────────────────────────
btn_frame = tk.Frame(root, bg="#1a1a2e", pady=8)
btn_frame.pack()

style_btn = {"font": FONT_BTN, "relief": "flat", "padx": 18, "pady": 8, "cursor": "hand2"}

tk.Button(btn_frame, text="🌐 Translate", command=translate_text,
          bg="#e94560", fg="white", **style_btn).pack(side="left", padx=6)
tk.Button(btn_frame, text="📋 Copy", command=copy_translation,
          bg="#3498db", fg="white", **style_btn).pack(side="left", padx=6)
tk.Button(btn_frame, text="🔊 Speak", command=speak_translation,
          bg="#9b59b6", fg="white", **style_btn).pack(side="left", padx=6)
tk.Button(btn_frame, text="🗑️ Clear", command=clear_all,
          bg="#555577", fg="white", **style_btn).pack(side="left", padx=6)

# ── Status bar ────────────────────────────────────────────────────────────────
status_label = tk.Label(root, text="", font=("Segoe UI", 10),
                        bg="#1a1a2e", fg="#7f8c8d")
status_label.pack(pady=(0, 8))

# ── Style Comboboxes ──────────────────────────────────────────────────────────
style = ttk.Style()
style.theme_use("clam")
style.configure("TCombobox", fieldbackground="#0f3460", background="#0f3460",
                foreground="#e0e0f0", selectbackground="#e94560",
                selectforeground="white")

root.mainloop()
