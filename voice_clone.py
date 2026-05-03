import os
import sys
import torch
import warnings
warnings.filterwarnings("ignore")

sys.path.insert(0, r"c:\Users\grick\OneDrive\Рабочий стол\dnk\titanic\audio\OpenVoice")

# === НАСТРОЙКИ ===
TEXT_FILE      = r"C:\Users\grick\OneDrive\Рабочий стол\dnk\titanic\audio\translate\tata_translate.txt"
REFERENCE_FILE = r"C:\Users\grick\OneDrive\Рабочий стол\dnk\titanic\audio\ref\Tata voice reference.MP3"
OUTPUT_FILE    = r"C:\Users\grick\OneDrive\Рабочий стол\dnk\titanic\audio\tests\tata_cloned_en.wav"
CHECKPOINTS    = r"C:\Users\grick\OneDrive\Рабочий стол\dnk\titanic\audio\OpenVoice\checkpoints_v2\checkpoints"
TEMP_DIR       = r"C:\Users\grick\OneDrive\Рабочий стол\dnk\titanic\audio\tests\tmp"
# =================

os.makedirs(TEMP_DIR, exist_ok=True)
device = "cpu"

# --- Шаг 1: читаем текст ---
with open(TEXT_FILE, "r", encoding="utf-8") as f:
    text = f.read().strip()
print(f"Текст ({len(text)} символов):\n{text[:100]}...\n")

# --- Шаг 2: генерируем базовый TTS через gTTS ---
print("Генерируем базовый английский TTS (gTTS)...")
from gtts import gTTS
from pydub import AudioSegment

tmp_mp3 = os.path.join(TEMP_DIR, "base_tts.mp3")
tmp_wav = os.path.join(TEMP_DIR, "base_tts.wav")

gTTS(text=text, lang="en", tld="us").save(tmp_mp3)
AudioSegment.from_mp3(tmp_mp3).export(tmp_wav, format="wav")
print(f"Базовый TTS готов: {tmp_wav}\n")

# --- Шаг 3: извлекаем тембр из референса ---
print("Извлекаем тембр голоса из референса...")
from openvoice import se_extractor
from openvoice.api import ToneColorConverter

converter = ToneColorConverter(
    os.path.join(CHECKPOINTS, "converter", "config.json"),
    device=device
)
converter.load_ckpt(os.path.join(CHECKPOINTS, "converter", "checkpoint.pth"))

target_se, _ = se_extractor.get_se(REFERENCE_FILE, converter, vad=False)
print("Тембр референса извлечён.\n")

# --- Шаг 4: загружаем базовый SE для английского ---
print("Применяем клонирование голоса...")
base_se = torch.load(
    os.path.join(CHECKPOINTS, "base_speakers", "EN", "en_default_se.pth"),
    map_location=device
)

# --- Шаг 5: конвертируем голос ---
converter.convert(
    audio_src_path=tmp_wav,
    src_se=base_se,
    tgt_se=target_se,
    output_path=OUTPUT_FILE,
    message="@OpenVoice"
)

print(f"Готово! Файл сохранён: {OUTPUT_FILE}")
