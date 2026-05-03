import whisper
import os

AUDIO_FILE = r"C:\Users\grick\OneDrive\Рабочий стол\dnk\titanic\audio\ref\Tata voice reference.MP3"
OUTPUT_FILE = r"C:\Users\grick\OneDrive\Рабочий стол\dnk\titanic\audio\transcribe\tata_transcript.txt"

if os.path.exists(AUDIO_FILE):
    print(f"Файл найден! Размер: {os.path.getsize(AUDIO_FILE)} байт")
else:
    print(f"Файл НЕ найден: {AUDIO_FILE}")
    exit(1)

print("\nЗагрузка модели Whisper (medium — лучше для русского)...")
model = whisper.load_model("medium")

print("Начинаем транскрибацию...")
result = model.transcribe(AUDIO_FILE, language="ru")

print("\n=== РЕЗУЛЬТАТ ===")
print(result["text"])

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(result["text"])

print(f"\nГотово! Результат сохранён в {OUTPUT_FILE}")