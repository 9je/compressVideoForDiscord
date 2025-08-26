# Video Compressor for Discord

A simple Python script to compress short video clips to under 10 MB for sharing on Discord. Supports two-pass encoding for optimal quality.

---

## Features

* Compress videos under 10 MB with minimal quality loss
* Two-pass encoding using H.264
* Works with `.mp4`, `.mov`, `.mkv`, `.avi`, `.webm`, `.flv`, `.wmv`
* Progress bar with colored terminal output
* GUI file selection via Tkinter

---

## Requirements

* Python 3.8+
* [Colorama](https://pypi.org/project/colorama/) for colored terminal output
* `ffmpeg.exe` and `ffprobe.exe` (bundled from static build)

---

## Installation

1. Clone or download this repository.

2. Install Python dependencies:

```bash
pip install -r requirements.txt
```

> `requirements.txt` should contain:

```
colorama>=0.4.6
```

3. Download `ffmpeg.exe` and `ffprobe.exe`:

* Go to [https://www.gyan.dev/ffmpeg/builds/ffmpeg-git-full.7z](https://www.gyan.dev/ffmpeg/builds/ffmpeg-git-full.7z)
* Extract the zip.
* Inside the `bin` folder, copy `ffmpeg.exe` and `ffprobe.exe` into the same folder as the Python script.

---

## Usage

1. Run the Python script:

```bash
python main.py
```

2. A GUI window will open to select the video you want to compress.

3. Choose where to save the compressed file.

4. Wait for the progress bar to finish. The compressed file will be saved to the chosen location.

---

## Building as a Standalone EXE

1. Install PyInstaller if you don’t have it:

```bash
pip install pyinstaller
```

2. Build the EXE and bundle `ffmpeg.exe` and `ffprobe.exe` inside:

```bash
pyinstaller --onefile --add-binary "ffmpeg.exe;." --add-binary "ffprobe.exe;." main.py
```

3. After building, the EXE will be located in the `dist` folder.

4. You can now distribute the single EXE — no need to install Python or external binaries.

---

## Notes

* Tkinter is included with Python on Windows, so no extra installation is needed for it.
* The script automatically calculates the optimal bitrate to fit the video under 10 MB while preserving quality.
* You can rerun the script to compress additional videos without restarting.
