# YouTube Video Downloader

A lightweight Tkinter desktop GUI built on top of [yt-dlp](https://github.com/yt-dlp/yt-dlp) to download videos as **MP4** or extract audio as **MP3**, with real-time progress updates and ANSI escape sequence cleanup.

## Features

- Simple graphical interface (`yt_video_downloader.py`) with no console window when built with `--noconsole`
- Format selector for **MP4** (best video + audio merged) and **MP3** (audio extraction at 192 kbps)
- Destination folder picker (defaults to the user's `Downloads` folder)
- Threaded downloads so the UI stays responsive, plus ANSI color stripping in the status bar

## Prerequisites

- **FFmpeg** installed and available in `PATH` (required for merging video/audio streams and converting to MP3)
- A supported JavaScript runtime (such as Deno or Node.js) if required by `yt-dlp` for full YouTube extraction support
- For running from source: **Python 3** with `tkinter` and `yt-dlp`

## Installation & Usage

### Option 1: Windows Executable (Releases)

1. Go to the **Releases** page and download the latest `.zip` archive.
2. Extract the archive and run `YouTubeDownloader.exe`.
3. Paste a video URL, choose the output folder and format (`MP4` or `MP3`), and click **Download**.

> Note: Because the binary is not code-signed, Windows SmartScreen or antivirus software may show a warning on first launch. You can verify the file against the SHA-256 checksum published in the release notes.

### Option 2: Run from Source

```bash
pip install -r requirements.txt
python yt_video_downloader.py
```

## License

This project is licensed under the [PolyForm Noncommercial License 1.0.0](LICENSE).
