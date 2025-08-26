import subprocess
import os
import math
import sys
import re
import tkinter as tk
from tkinter import filedialog
from colorama import init, Fore, Style

init(autoreset=True)

def resource_path(filename):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, filename)
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)

FFMPEG = resource_path("ffmpeg.exe")
FFPROBE = resource_path("ffprobe.exe")

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")
    if os.name == "nt":
        os.system("title Compress video under 10mb")

def run_ffmpeg_with_progress(cmd, duration):
    process = subprocess.Popen(
        cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, universal_newlines=True
    )

    time_pattern = re.compile(r"time=(\d+):(\d+):(\d+\.\d+)")
    bar_length = 40

    while True:
        line = process.stderr.readline()
        if not line:
            break
        match = time_pattern.search(line)
        if match:
            h, m, s = match.groups()
            current_time = int(h) * 3600 + int(m) * 60 + float(s)
            progress = min(current_time / duration, 1.0)
            filled = int(bar_length * progress)
            bar = "#" * filled + "-" * (bar_length - filled)
            sys.stdout.write(f"\r{Fore.CYAN}[{bar}] {progress*100:5.1f}%{Style.RESET_ALL}")
            sys.stdout.flush()

    process.wait()

    filled = bar_length
    bar = "#" * filled
    sys.stdout.write(f"\r{Fore.CYAN}[{bar}] {100:5.1f}%{Style.RESET_ALL}\n")
    sys.stdout.flush()

    return process.returncode

def compress_for_discord(max_size_mb=10):
    clear_screen()
    print(Fore.GREEN + "==== Video Compressor for Discord (≤10 MB) ====" + Style.RESET_ALL)

    root = tk.Tk()
    root.withdraw()

    input_file = filedialog.askopenfilename(
        title="Select a video to compress",
        filetypes=[("Video files", "*.mp4 *.mov *.mkv *.avi *.webm *.flv *.wmv")]
    )
    if not input_file:
        print(Fore.RED + "No input file selected." + Style.RESET_ALL)
        return False

    output_file = filedialog.asksaveasfilename(
        title="Save compressed video as",
        defaultextension=".mp4",
        filetypes=[("MP4 file", "*.mp4")]
    )
    if not output_file:
        print(Fore.RED + "No output file selected." + Style.RESET_ALL)
        return False

    result = subprocess.run(
        [FFPROBE, "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", input_file],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT
    )
    duration = float(result.stdout)

    safe_size_mb = max_size_mb * 0.95
    max_bits = safe_size_mb * 8 * 1024 * 1024
    target_bitrate = math.floor(max_bits / duration)
    audio_bitrate = 128_000
    video_bitrate = max(target_bitrate - audio_bitrate, 100_000)

    print(Fore.YELLOW + "Duration: " + Fore.WHITE + f"{duration:.2f}s" + Style.RESET_ALL)
    print(Fore.YELLOW + "Target video bitrate: " + Fore.WHITE + f"{video_bitrate/1000:.1f} kbps" + Style.RESET_ALL)
    print(Fore.YELLOW + "Target audio bitrate: " + Fore.WHITE + f"{audio_bitrate/1000:.1f} kbps" + Style.RESET_ALL)

    print(Fore.MAGENTA + "First pass..." + Style.RESET_ALL)
    run_ffmpeg_with_progress([
        FFMPEG, "-y", "-i", input_file,
        "-c:v", "libx264", "-b:v", str(video_bitrate),
        "-pass", "1", "-an", "-f", "mp4", os.devnull
    ], duration)

    print(Fore.MAGENTA + "Second pass..." + Style.RESET_ALL)
    run_ffmpeg_with_progress([
        FFMPEG, "-y", "-i", input_file,
        "-c:v", "libx264", "-b:v", str(video_bitrate),
        "-pass", "2", "-c:a", "aac", "-b:a", str(audio_bitrate),
        output_file
    ], duration)

    final_size = os.path.getsize(output_file) / 1024
    print(Fore.GREEN + "Compressed file saved to: " + Fore.WHITE + f"{output_file}" + Style.RESET_ALL)
    print(Fore.CYAN + "Final file size: " + Fore.WHITE + f"{final_size:.0f} KB" + Style.RESET_ALL)

    return True

if __name__ == "__main__":
    while True:
        success = compress_for_discord()
        choice = input(Fore.WHITE + "Do you want to compress another video? (y/n): " + Style.RESET_ALL).strip().lower()
        if choice != "y":
            break
