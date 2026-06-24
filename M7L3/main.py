import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator, LANGUAGES

duration = 5  # segundos de grabación
sample_rate = 44100

print("Habla ahora...")
recording = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=1,
    dtype="int16"
)
sd.wait()

wav.write("output.wav", sample_rate, recording)
print("Grabación completa, ahora reconociendo...")

recognizer = sr.Recognizer()

text = ""

with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio, language="es")
        print("Dijiste:", text)
    except sr.UnknownValueError:
        print("No se pudo reconocer el habla.")
    except sr.RequestError as e:
        print(f"Error del servicio: {e}")

if text:
    translator = Translator()

    lang = input("¿A qué idioma debo traducir? (ej: 'en' - inglés, 'es' - español, 'ru' - ruso, 'pt' - portugués, 'pl' - polaco, 'tr' - turco, ): ").lower()

    # Validar si el idioma existe en googletrans
    if lang not in LANGUAGES:
        print("❌ No existe este idioma")
    else:
        translated = translator.translate(text, dest=lang)
        print("🌍 Traducción:", translated.text)

