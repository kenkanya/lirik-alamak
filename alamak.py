import time
import sys

def printLyrics():
    lines = [
        ("Ulah siapa yang bisa buatku begini gila?", 6),
        ("Ini bahagia apa menderita?", 4),
        ("Langit lagi bagus-bagusnya", 3.5),
        ("Tapi bagiku biasa saja", 2.5),
        ("Dia buatku terkesima", 3.4),
        ("Menyapamu tak berani, menciummu apalagi", 5.3),
        ("Mata, pundak, lutut, kaki", 2.9),
        ("Gemetar ku berdiri", 1.5),
        ("Kalau sampai kumiliki", 2.9),
        ("Tak mau ku tidur lagi", 3),
        ("Alamat malah nanti kau pergi", 4.7),
        ("Kalau ada sembilan nyawa",4.6),
        ("Mau samamu saja semuanya", 5),
        ("Ini dada isinya kamu semua", 8.8),
        ("Alamak inikah jatuh cinta?", 6),
    ]

    for text, total_time in lines:
        text = text.strip()
        if len(text) == 0:
            continue
        delay = total_time / len(text)  # waktu delay antar karakter
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()  # ganti baris setelah satu lirik

printLyrics()
