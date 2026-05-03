import subprocess
import sys
import os

# === НАСТРОЙКИ ===
INPUT_FILE  = r"C:\Users\grick\OneDrive\Рабочий стол\dnk\titanic\audio\ref\Tata voice reference.MP3"
OUTPUT_FILE = r"C:\Users\grick\OneDrive\Рабочий стол\dnk\titanic\audio\ref\Tata voice reference.mp4"
# =================
# Поддерживаемые форматы:
#   Аудио: mp3, wav, aac, flac, ogg, m4a
#   Видео: mp4, mov, webm, avi, mkv
#   Аудио → Видео (mp4/mov/webm): добавляется чёрный фон автоматически

def convert(input_path, output_path):
    if not os.path.exists(input_path):
        print(f"Файл не найден: {input_path}")
        sys.exit(1)

    in_ext  = os.path.splitext(input_path)[1].lower()
    out_ext = os.path.splitext(output_path)[1].lower()

    audio_formats = {".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"}
    video_formats = {".mp4", ".mov", ".webm", ".avi", ".mkv"}

    audio_to_video = in_ext in audio_formats and out_ext in video_formats

    if audio_to_video:
        cmd = [
            "ffmpeg", "-y",
            "-i", input_path,
            "-f", "lavfi", "-i", "color=c=black:size=640x480:rate=25",
            "-shortest",
            "-c:v", "libx264",
            "-c:a", "aac", "-b:a", "192k",
            output_path
        ]
    else:
        cmd = ["ffmpeg", "-y", "-i", input_path, output_path]

    print(f"Конвертирую: {os.path.basename(input_path)} → {os.path.basename(output_path)}")
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode == 0:
        size = os.path.getsize(output_path) / 1024 / 1024
        print(f"Готово! Файл сохранён: {output_path} ({size:.1f} MB)")
    else:
        print("Ошибка ffmpeg:")
        print(result.stderr[-1000:])
        sys.exit(1)

convert(INPUT_FILE, OUTPUT_FILE)
