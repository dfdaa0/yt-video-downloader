import os
import re
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import yt_dlp

ANSI_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")


def clean_ansi(text: str) -> str:
    return ANSI_RE.sub("", text or "").strip()


def choose_folder():
    folder = filedialog.askdirectory(initialdir=dest_var.get() or ".")
    if folder:
        dest_var.set(folder)


def start_download():
    url = url_var.get().strip()
    destination = dest_var.get().strip() or "."
    file_format = format_var.get()

    if not url:
        messagebox.showwarning("Warning", "Please paste the video URL.")
        return

    btn_download.config(state="disabled")
    progress_var.set(0)
    status_var.set("Preparing...")

    def worker():
        def hook(d):
            if d["status"] == "downloading":
                total = d.get("total_bytes") or d.get("total_bytes_estimate") or 0
                downloaded = d.get("downloaded_bytes", 0)
                if total > 0:
                    pct = (downloaded / total) * 100
                    root.after(0, lambda p=pct: progress_var.set(p))
                speed = clean_ansi(d.get("_speed_str", ""))
                eta = clean_ansi(d.get("_eta_str", ""))
                root.after(0, lambda: status_var.set(f"Downloading... {speed}  ETA {eta}"))
            elif d["status"] == "finished":
                root.after(0, lambda: status_var.set("Processing / merging..."))

        ydl_opts = {
            "paths": {"home": destination},
            "progress_hooks": [hook],
            "noplaylist": True,
        }

        if file_format == "MP3":
            ydl_opts["format"] = "bestaudio/best"
            ydl_opts["postprocessors"] = [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }
            ]
        else:
            ydl_opts["format"] = "bv*+ba/b"
            ydl_opts["merge_output_format"] = "mp4"

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            root.after(0, lambda: progress_var.set(100))
            root.after(0, lambda: status_var.set("Completed!"))
            root.after(0, lambda: messagebox.showinfo("Done", "Download finished."))
        except Exception as exc:
            root.after(0, lambda: status_var.set("Download error."))
            root.after(0, lambda e=str(exc): messagebox.showerror("Error", e))
        finally:
            root.after(0, lambda: btn_download.config(state="normal"))

    threading.Thread(target=worker, daemon=True).start()


root = tk.Tk()
root.title("YouTube Downloader (yt-dlp)")
root.geometry("540x210")
root.resizable(False, False)

url_var = tk.StringVar()
dest_var = tk.StringVar(value=os.path.join(os.path.expanduser("~"), "Downloads"))
format_var = tk.StringVar(value="MP4")
progress_var = tk.DoubleVar(value=0)
status_var = tk.StringVar(value="Waiting for URL")

pad = {"padx": 12, "pady": 6}

tk.Label(root, text="Video URL:").grid(row=0, column=0, sticky="w", **pad)
tk.Entry(root, textvariable=url_var, width=52).grid(row=0, column=1, columnspan=2, sticky="ew", **pad)

tk.Label(root, text="Save to:").grid(row=1, column=0, sticky="w", **pad)
tk.Entry(root, textvariable=dest_var, width=40).grid(row=1, column=1, sticky="ew", **pad)
tk.Button(root, text="Browse...", command=choose_folder).grid(row=1, column=2, **pad)

tk.Label(root, text="Format:").grid(row=2, column=0, sticky="w", **pad)
ttk.Combobox(root, textvariable=format_var, values=["MP4", "MP3"], state="readonly", width=12).grid(
    row=2, column=1, sticky="w", **pad
)

btn_download = tk.Button(root, text="Download", command=start_download, width=14)
btn_download.grid(row=2, column=2, **pad)

ttk.Progressbar(root, variable=progress_var, maximum=100).grid(
    row=3, column=0, columnspan=3, sticky="ew", padx=12, pady=10
)
tk.Label(root, textvariable=status_var, anchor="w").grid(
    row=4, column=0, columnspan=3, sticky="ew", padx=12
)

root.mainloop()
