import tkinter as tk
import time
import threading

# --- Lyrics with duration per line (seconds) ---
lyrics_with_time = [
    ("ආදරෙන් ආදරෙන් මං බලා උන්නා", 9.0),
    ("හීනයෙන් හීනයේ ඔව් ඔබම උන්නා", 8.0),
    ("පියඹලා අඩඳුරේ තරු කඩා දුන්නා", 8.0),
    ("ඒ තරම් ආදරේ ඔබටමයි හින්දා", 8.0),
    ("",0.0),
    ("සිහිනෙකින් හෝ එන්න සිඹිනෙමි රෑ පුරා", 5.0),
    ("මාගේ වී ලංවෙන්න පෙම් ඕවිල්ලේ පාවෙලා", 4.0),
    ("ඈතින් මෑතින් මං නෙත් ඔබේ බලා ඉන්නම්", 4.0),
    ("පාරාදීසේ නම් දැක්කේ ඇස් අග්ගිස්සෙන් මං..", 4.0),
    ("ඈතින් මෑතින් මං නෙත් ඔබේ බලා ඉන්නම්", 4.0),
    ("පාරාදීසේ නම් දැක්කේ ඇස් අග්ගිස්සෙන් මං..", 4.0),
    ("ඈතින් මෑතින් මං නෙත් ඔබේ බලා ඉන්නම්", 4.0),
    ("පාරාදීසේ නම් දැක්කේ ඇස් අග්ගිස්සෙන් මං..", 4.0),
    ("", 0.0),
    ("music...",16.0),
    ("", 0.0),
    ("පාලුවෙන් පාලුවෙන් රැය පුරා ඉන්නා", 7.0),
    ("හේතුවෙන් හේතුවේ ඔබ ගැනම හෙව්වා", 9.0),
    ("හමුවෙනා තුරු මෙසේ රැඳෙමි මං මගබලා", 8.0),
    ("ඔබ ගෙනා මදහසේ පැහැය හද මව මවා", 6.0),
    ("", 0.0),
    ("music...", 14.5),
    ("දැක්කේ ඇස් අග්ගිස්සෙන් මං...", 3.0),
    ("", 0.0),
    ("ඈතින් මෑතින් මං නෙත් ඔබේ බලා ඉන්නම්", 4.0),
    ("පාරාදීසේ නම් දැක්කේ ඇස් අග්ගිස්සෙන් මං..", 4.0),
    ("", 0.0),
    ("සිහිනෙකින් හෝ එන්න සිඹිනෙමි රෑ පුරා", 5.0),
    ("මාගේ වී ලංවෙන්න පෙම් ඕවිල්ලේ පාවෙලා", 3.0),
    ("", 0.0),
    ("ඈතින් මෑතින් මං නෙත් ඔබේ බලා ඉන්නම්", 3.0),
    ("පාරාදීසේ නම් දැක්කේ ඇස් අග්ගිස්සෙන් මං..", 3.0),
    ("ඈතින් මෑතින් මං නෙත් ඔබේ බලා ඉන්නම්", 3.0),
    ("පාරාදීසේ නම් දැක්කේ ඇස් අග්ගිස්සෙන් මං..", 3.0)

]

# --- Function to animate lyrics ---
def animate_lyrics():
    if True:
        text_box.delete("1.0", tk.END)
        for line, duration in lyrics_with_time:
            if len(line) == 0:  # Empty line
                time.sleep(duration)
                text_box.insert(tk.END, "\n")
                continue

            char_delay = duration / max(len(line), 1)
            for char in line:
                text_box.insert(tk.END, char)
                text_box.see(tk.END)
                text_box.update()
                time.sleep(char_delay)
            text_box.insert(tk.END, "\n")
            text_box.update()
            time.sleep(0.1)  # small buffer between lines

# --- Tkinter setup ---
root = tk.Tk()
root.title("🎵 ඇතින් මෑතින් මං 🎵")
root.geometry("800x400")
root.configure(bg="#111111")

text_box = tk.Text(
    root,
    wrap="word",
    font=("Iskoola Pota", 20),
    bg="#111111",
    fg="#00ffcc",
    relief="flat"
)
text_box.pack(padx=20, pady=20, fill="both", expand=True)

# --- Start animation thread ---
threading.Thread(target=animate_lyrics, daemon=True).start()

root.mainloop()
