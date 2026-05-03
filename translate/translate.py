import os

# --- DeepL API (требует карту, закомментировано) ---
# import deepl
# API_KEY = "YOUR_DEEPL_API_KEY_HERE"
# translator = deepl.Translator(API_KEY)
# result = translator.translate_text(text, source_lang="RU", target_lang="EN-US")
# translation = result.text
# ---------------------------------------------------

from deep_translator import GoogleTranslator

INPUT_FILE  = r"C:\Users\grick\OneDrive\Рабочий стол\dnk\titanic\audio\transcribe\tata_transcript.txt"
OUTPUT_FILE = r"C:\Users\grick\OneDrive\Рабочий стол\dnk\titanic\audio\translate\tata_translation_en.txt"

if not os.path.exists(INPUT_FILE):
    print(f"Файл не найден: {INPUT_FILE}")
    exit(1)

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    text = f.read().strip()

print(f"Исходный текст ({len(text)} символов):")
print(text)
print()

translation = GoogleTranslator(source="ru", target="en").translate(text)

print("=== ПЕРЕВОД (EN) ===")
print(translation)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write(translation)

print(f"\nГотово! Сохранено в {OUTPUT_FILE}")
