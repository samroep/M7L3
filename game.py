import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random

#kamus kata
words_by_level = {
    "mudah": ["kucing", "anjing", "apel", "susu", "matahari", "rumah", "mobil", "buku", "meja", "kursi", "pohon", "air", "api", "hujan", "awan", "bunga", "ikan", "burung", "bola", "sepeda"],
  "sedang": ["pisang", "sekolah", "teman", "jendela", "kuning", "merah", "perhiasan", "kunci", "rumah", "mobil"],
  "sulit": ["teknologi", "universitas", "informasi", "pengucapan", "imajinasi", "komunikasi", "pengembangan", "pembelajaran", "pengetahuan", "kebudayaan"]
}

#kode print untuk menampilkan kata-kata berdasarkan level
print("Selamat datang di permainan terjemahan kata!")
print("kamu akan diberi beberapa kata untuk diterjemahkan kebahasa Spanyol.")
print("Pilih level kesulitan:")
print("1. Mudah")
print("2. Sedang")
print("3. Sulit")

level_choice = input("Masukkan pilihan (1/2/3): ")

if level_choice == "1":
    word_list = words_by_level["mudah"]
elif level_choice == "2":
    word_list = words_by_level["sedang"]
elif level_choice == "3":
    word_list = words_by_level["sulit"]
else:
    print("Pilihan tidak valid.")
    exit()

#print silahkan terjemahkan kata yang di dapat
print("Silahkan terjemahkan kata-kata berikut:")

#instilisasi alat
recognizer = sr.Recognizer()
translator = Translator()

score = 0
game_over = 3
random.shuffle(word_list)

for word in word_list:

    print("Terjemahkan kata:", word)
    input("kalau sudah siap, tekan enter untuk menjawab")

    duration = 5  # durasi rekaman dalam detik
    sample_rate = 44100  # sample rate dalam Hz
    print("speak now...")
    recording = sd.rec(
    int(duration * sample_rate),  # jumlah contoh rekaman
    samplerate=sample_rate,       # sample rate
    channels=1,                   # 1 berarti rekaman tunggal
    dtype="int16")                # tipe data untuk contoh rekaman
    sd.wait()  # menunggu rekaman selesai


    wav.write("output.wav", sample_rate, recording)
    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="es-ES")
        print("Kamu mengatakan :", text)

        translated = translator.translate(word, src="id", dest='es')
        print(f"🌍 Terjemahan bahasa yang benar: {translated.text}")

        if text.lower() == translated.text.lower():
            print("✅ Jawaban benar!")
            score += 1

        else:
            print("❌ Jawaban salah!")
            game_over -=1
            if game_over == 0:
                print("Game Over! Kamu kehabisan kesempatan.")
                break

    except sr.UnknownValueError:             # - jika Google tidak dapat mengenali suara karena bising atau sepi
        print("Suara tidak dapat dikenali")
    except sr.RequestError as e:             # - jika tidak ada koneksi internet atau API tidak tersedia
        print(f"Service error: {e}")

print("Permainan selesai!")
print(f"Skor akhir kamu: {score}/{len(word_list)}")