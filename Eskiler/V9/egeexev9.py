# ege_v9_full.py
import os
import sys
import time
import json
import random
import threading
import requests
from datetime import datetime

# Optional imports
try:
    import pyttsx3
    TTS_OK = True
except Exception:
    TTS_OK = False

try:
    import wikipedia
    wikipedia.set_lang("tr")
    WIKI_OK = True
except Exception:
    WIKI_OK = False

# Cross-platform sound helper
def play_beep(freq=700, duration=200):
    """Play a short beep. Uses winsound on Windows; fallback prints bell."""
    try:
        if os.name == "nt":
            import winsound
            winsound.Beep(freq, duration)
        else:
            # On many terminals '\a' may produce a beep sound
            sys.stdout.write('\a')
            sys.stdout.flush()
    except Exception:
        pass

# Files & settings
SETTINGS_FILE = "ege_settings.json"
NOTES_FILE = "ege_notes.json"
REMINDERS_FILE = "ege_reminders.json"
COMMAND_LOG = "komut_log.txt"

# global hata sayaci
hata_sayisi = 0

# load/save settings
def load_settings():
    if os.path.exists(SETTINGS_FILE):
        try:
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}
    return {}

def save_settings(d):
    try:
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

ayarlar = load_settings()

# TTS engine
if TTS_OK:
    try:
        engine = pyttsx3.init()
    except Exception:
        engine = None
        TTS_OK = False
else:
    engine = None

def konus(metin):
    if TTS_OK and engine:
        try:
            engine.say(metin)
            engine.runAndWait()
        except Exception:
            pass

# load notes & reminders
def load_json_file(path):
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []

def save_json_file(path, data):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

notes = load_json_file(NOTES_FILE)
reminders = load_json_file(REMINDERS_FILE)

# Command logging
def log_command(cmd):
    try:
        with open(COMMAND_LOG, "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now().isoformat()}] {cmd}\n")
    except Exception:
        pass

# -------------------------
# Animated ASCII logo (EGE.EXE)
# -------------------------
EGE_LOGO = [
" #######    ####   #######           #######  ##  ##   #######",
"  ##   #   ##  ##   ##   #            ##   #  ##  ##    ##   #",
"  ## #    ##        ## #              ## #     ####     ## #",
"  ####    ##        ####              ####      ##      ####",
"  ## #    ##  ###   ## #              ## #     ####     ## #",
"  ##   #   ##  ##   ##   #            ##   #  ##  ##    ##   #",
" #######    #####  #######           #######  ##  ##   #######",
]

def animasyonlu_logo(wait=0.12):
    os.system("cls" if os.name == "nt" else "clear")
    for line in EGE_LOGO:
        print(line)
        time.sleep(wait)
    play_beep(900, 200)
    time.sleep(0.25)
    print("\nHoş geldin!\n")
    konus("Ege exe'ye hoş geldin.") if TTS_OK else None


# -------------------------
# Matrix tarzı yükleniyor efekti
# -------------------------
def matrix_yukleniyor(duration=4):
    cols = 80
    try:
        cols = os.get_terminal_size().columns
    except Exception:
        cols = 80
    height = min(20, max(8, cols // 6))
    charset = "01"
    start = time.time()
    progress = 0
    while time.time() - start < duration:
        print("\033[92m", end="")  # green
        for _ in range(height):
            line = "".join(random.choice(charset) for _ in range(cols))
            print(line)
        progress = int((time.time() - start) / duration * 100)
        if progress > 100:
            progress = 100
        print("\033[0mYükleniyor: %{:<3}".format(progress), end="\r")
        time.sleep(0.25)
        if time.time() - start < duration:
            os.system("cls" if os.name == "nt" else "clear")
    print("\nYükleme tamamlandı! ✅")
    play_beep(1000, 200)

# -------------------------
# Sahte güncelleme ekranı
# -------------------------
def sahte_guncelleme():
    print("Ege.exe güncelleme başlatılıyor...\n")
    for p in range(0, 101, 5):
        print(f"%{p} tamamlandı...", end="\r")
        play_beep(600 + p*3, 40)
        time.sleep(0.12)
    print("\nGüncelleme Başarılı ✅\n")
    play_beep(1200, 300)

# -------------------------
# Gizli komut / easter egg
# -------------------------
def gizli_komut_egozel():
    mesaj = "Ege.exe: Sen bu programın gerçek sahibisin! 🚀✨"
    for i in range(len(mesaj) + 1):
        print(mesaj[:i], end="\r", flush=True)
        time.sleep(0.04)
    print("\n")
    play_beep(1100, 180)
    konus("Sahip modu etkin.") if TTS_OK else None

# -------------------------
# Notes API (add/show/delete)
# -------------------------
def add_note(text):
    notes.append({"time": datetime.now().isoformat(), "text": text})
    save_json_file(NOTES_FILE, notes)
    print("✅ Not kaydedildi.")
    konus("Not kaydedildi.") if TTS_OK else None

def show_notes():
    if not notes:
        print("Hiç not yok.")
        return
    for i, n in enumerate(notes, 1):
        t = datetime.fromisoformat(n["time"]).strftime("%Y-%m-%d %H:%M")
        print(f"{i}. [{t}] {n['text']}")

def delete_note(idx):
    try:
        idx = int(idx)
        if 1 <= idx <= len(notes):
            removed = notes.pop(idx - 1)
            save_json_file(NOTES_FILE, notes)
            print("Not silindi:", removed["text"])
        else:
            print("Geçersiz not numarası.")
    except Exception:
        print("Geçerli bir numara gir.")

# -------------------------
# Reminders (background thread)
# -------------------------
def add_reminder(dt_str, message):
    try:
        dt = datetime.strptime(dt_str, "%Y-%m-%d %H:%M")
        if dt < datetime.now():
            print("Geçmiş bir zaman olamaz.")
            return
        reminders.append({"time": dt_str, "msg": message, "done": False})
        save_json_file(REMINDERS_FILE, reminders)
        print("✅ Hatırlatıcı kaydedildi.")
        konus("Hatırlatıcı kaydedildi.") if TTS_OK else None
    except Exception:
        print("Zaman formatı yanlış. Örnek: 2025-08-10 15:30")

def reminder_worker():
    while True:
        now = datetime.now()
        changed = False
        for r in reminders:
            if not r.get("done", False):
                rtime = datetime.strptime(r["time"], "%Y-%m-%d %H:%M")
                if now >= rtime:
                    print("\n" + "="*40)
                    print("⏰ HATIRLATICI:", r["msg"])
                    print("="*40 + "\n")
                    konus(f"Hatırlatma: {r['msg']}") if TTS_OK else None
                    r["done"] = True
                    changed = True
        if changed:
            save_json_file(REMINDERS_FILE, reminders)
        time.sleep(20)

# -------------------------
# File management
# -------------------------
def list_files(folder):
    if not os.path.exists(folder):
        print("Klasör bulunamadı:", folder)
        return
    try:
        items = os.listdir(folder)
        if not items:
            print("Klasör boş:", folder)
            return
        print(f"{folder} içeriği:")
        for it in items:
            print("-", it)
    except Exception as e:
        print("Hata:", e)

def create_file(name):
    if os.path.exists(name):
        print("Dosya zaten var:", name)
        return
    try:
        with open(name, "w", encoding="utf-8") as f:
            f.write("")
        print("Dosya oluşturuldu:", name)
    except Exception as e:
        print("Hata:", e)

def remove_file(name):
    if not os.path.exists(name):
        print("Dosya bulunamadı:", name)
        return
    try:
        os.remove(name)
        print("Dosya silindi:", name)
    except Exception as e:
        print("Hata:", e)

# -------------------------
# XOX (tic-tac-toe) with AI/human choice
# -------------------------
def xox_game():
    print("XOX oyununa hoş geldin!")
    while True:
        sel = input("Rakip seç: 1) AI  2) İnsan  (1/2): ").strip()
        if sel == "1":
            ai = True
            break
        elif sel == "2":
            ai = False
            break
        else:
            print("Lütfen 1 veya 2 yaz.")

    board = [" "] * 9

    def print_board():
        print()
        for r in range(3):
            print(" " + " | ".join(board[r*3:(r+1)*3]))
            if r < 2:
                print("---+---+---")
        print()

    def check_win(b, p):
        wins = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]
        for combo in wins:
            if all(b[i] == p for i in combo):
                return True
        return False

    def empty_cells(b):
        return [i for i,v in enumerate(b) if v == " "]

    turn = 0  # X starts
    print("X başlar!")
    while True:
        print_board()
        if turn == 0:
            # X human
            while True:
                try:
                    mv = int(input("X için pozisyon (1-9): ")) - 1
                    if mv in empty_cells(board):
                        board[mv] = "X"
                        break
                    else:
                        print("Geçersiz hamle.")
                except Exception:
                    print("1-9 arası sayı gir.")
        else:
            if ai:
                print("AI düşünüyor...")
                time.sleep(0.8)
                mv = random.choice(empty_cells(board))
                board[mv] = "O"
                print(f"AI hamlesi: {mv+1}")
            else:
                while True:
                    try:
                        mv = int(input("O için pozisyon (1-9): ")) - 1
                        if mv in empty_cells(board):
                            board[mv] = "O"
                            break
                        else:
                            print("Geçersiz hamle.")
                    except Exception:
                        print("1-9 arası sayı gir.")

        if check_win(board, "X"):
            print_board()
            print("X kazandı!")
            play_beep(1200, 200)
            break
        if check_win(board, "O"):
            print_board()
            print("O kazandı!")
            play_beep(900, 200)
            break
        if not empty_cells(board):
            print_board()
            print("Berabere!")
            break
        turn = 1 - turn

# -------------------------
# Password cracker simulation (per-character reveal, ~30s)
# -------------------------
def sifre_kirma_simulation(target="Ege@2022", total_time=30.0):
    print("🔒 Şifre kırma simülasyonu başlatıldı (tamamen sahte). Lütfen bekleyin...")
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@_!#%&"
    found = ["_"] * len(target)
    n = len(target)
    per_char_time = total_time / max(1, n)
    start_all = time.time()
    for i in range(n):
        start = time.time()
        while time.time() - start < per_char_time:
            # try random chars fast to show movement
            c = random.choice(chars)
            found[i] = c
            sys.stdout.write("\rBulunan: " + "".join(found))
            sys.stdout.flush()
            time.sleep(0.02)
            # small chance to discover earlier, but we ensure final correctness
            if random.random() < 0.02 and c == target[i]:
                break
        # set correct char
        found[i] = target[i]
        sys.stdout.write("\rBulunan: " + "".join(found) + "\n")
        sys.stdout.flush()
        time.sleep(0.15)
    elapsed = time.time() - start_all
    if elapsed < total_time:
        rem = total_time - elapsed
        time.sleep(min(rem, 1.5))
    print("\n✅ Şifre bulundu (SIMÜLASYON):", "".join(found))
    play_beep(1200, 200)
    konus("Şifre simülasyonu tamamlandı.") if TTS_OK else None

# -------------------------
# Calculator (simple eval with limited builtins)
# -------------------------
def calculator():
    print("Hesap makinesi. Çıkmak için 'çık' yaz.")
    while True:
        expr = input("Hesap> ").strip()
        if expr.lower() in ("çık", "exit", "q"):
            print("Hesap makinesi kapandı.")
            break
        try:
            # VERY limited eval environment
            allowed = {"abs": abs, "round": round, "min": min, "max": max}
            res = eval(expr, {"__builtins__": None}, allowed)
            print("Sonuç:", res)
        except Exception:
            print("Hatalı ifade veya izin verilmeyen işlem.")

# -------------------------
# Wikipedia wrapper
# -------------------------
def wiki_lookup(konu):
    if not WIKI_OK:
        print("Wikipedia modülü yüklü değil. 'pip install wikipedia' ile kur.")
        return
    try:
        ozet = wikipedia.summary(konu, sentences=2)
        print("\nWikipedia:\n", ozet)
        konus(ozet) if TTS_OK else None
    except Exception as e:
        print("Wikipedia araması başarısız:", str(e))

# -------------------------
# Error screen + counter + restart
# -------------------------
def hata_ekrani():
    global hata_sayisi
    hata_sayisi += 1
    # clear screen
    os.system("cls" if os.name == "nt" else "clear")
    print("\n" + "*"*39)
    print("*{:^37}*".format(" Oops! Ege.exe hata verdi! "))
    print("*"*39 + "\n")
    play_beep(400, 400)
    print("[1] Kapat")
    print("[2] Yeniden Başlat")
    print("[3] Yardım Al")
    if hata_sayisi > 3:
        print("\nHmm... Görünüşe göre Ege.exe hata vermeye devam ediyor.")
        print("Kodu kapatmayın ve hemen +905510584380 numarasını arayın. Numaradaki kişi size yeni kodu verecektir. (WhatsApp)\n")
    choice = input("Seçiminiz (1/2/3): ").strip()
    if choice == "1":
        print("Program kapatılıyor...")
        sys.exit(0)
    elif choice == "2":
        print("Yeniden başlatılıyor...")
        # safe restart
        try:
            os.execv(sys.executable, [sys.executable] + sys.argv)
        except Exception:
            print("Yeniden başlatma başarısız, çıkılıyor.")
            sys.exit(0)
    elif choice == "3":
        print("Yardım için 'yardım' yazabilirsiniz.")
    else:
        print("Geçersiz seçim. Program kapanıyor.")
        sys.exit(0)

# -------------------------
# Main command handler
# -------------------------
def ege_handle(cmd):
    log_command = cmd
    log_command and log_command  # placeholder to avoid linter; real logging below
    log_command = cmd
    log_command and log_command  # no-op
    log_command and log_command
    # record to log
    try:
        with open(COMMAND_LOG, "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now().isoformat()}] {cmd}\n")
    except Exception:
        pass

    k = cmd.strip()
    kl = k.lower()
    try:
        if kl in ("merhaba", "selam"):
            print(f"Merhaba {ayarlar.get('kullanici_adi','Ege')}! Ben Ege.exe v9.")
            konus(f"Merhaba {ayarlar.get('kullanici_adi','Ege')}!") if TTS_OK else None
        elif kl in ("saat kaç", "saatkaç"):
            now = datetime.now().strftime("%H:%M:%S")
            print("Şu an saat:", now)
            konus(f"Şu an saat {now}") if TTS_OK else None
        elif kl in ("bugün günlerden ne", "bugun günlerden ne"):
            print("Bugün:", datetime.now().strftime("%A, %d %B %Y"))
        elif kl == "yardım":
            print_help()
        elif kl == "logo":
            animasyonlu_logo()
        elif kl == "yükleniyor":
            matrix_yukleniyor()
        elif kl == "güncelle":
            sahte_guncelleme()
        elif kl == "ege özel":
            gizli_komut_egozel()
        elif kl == "xox":
            xox_game()
        elif kl == "şifre kır" or kl == "sifre kir":
            sifre_kirma_simulation()
        elif kl == "hesap makinesi" or kl == "hesap":
            calculator()
        elif kl.startswith("wiki "):
            topic = k[5:].strip()
            wiki_lookup(topic)
        elif kl.startswith("wiki"):
            topic = input("Ne hakkında arama yapayım? ")
            wiki_lookup(topic)
        elif kl.startswith("not ekle"):
            txt = k[8:].strip() if len(k) > 8 else input("Not metni: ")
            add_note(txt)
        elif kl == "notları göster" or kl == "notlari göster":
            show_notes()
        elif kl.startswith("not sil"):
            try:
                num = int(k.split()[-1])
                delete_note(num)
            except Exception:
                print("Doğru kullanım: not sil <numara>")
        elif kl == "hatırlatıcı ekle" or kl == "hatirlatıcı ekle":
            dt = input("Zaman (YYYY-AA-GG SS:DD): ")
            msg = input("Mesaj: ")
            add_reminder(dt, msg)
        elif kl == "notlar temizle" or kl == "notları temizle":
            confirm = input("Tüm notları silmek istediğine emin misin? (evet/hayır): ")
            if confirm.lower() == "evet":
                notes.clear()
                save_json_file(NOTES_FILE, notes)
                print("Tüm notlar silindi.")
        elif kl.startswith("hatırlatıcıları göster") or kl.startswith("hatirlat"):
            for i, r in enumerate(reminders,1):
                print(f"{i}. {r['time']} - {r['msg']} - {'✔' if r.get('done',False) else '❌'}")
        elif kl.startswith("dosya listele"):
            folder = input("Klasör (ör: .): ")
            list_files(folder)
        elif kl.startswith("dosya oluştur"):
            fn = input("Dosya adı (ör: test.txt): ")
            create_file(fn)
        elif kl.startswith("dosya sil"):
            fn = input("Silinecek dosya adı: ")
            remove_file(fn)
        elif kl == "konuş" or kl.startswith("konuş "):
            if not TTS_OK:
                print("Sesli konuşma (pyttsx3) yüklü değil.")
            else:
                text = k[6:].strip() if len(k) > 6 else input("Ne söyleyeyim? ")
                print("Ege.exe:", text)
                konus(text)
        elif kl == "komut geçmişi" or kl == "log":
            try:
                with open(COMMAND_LOG, "r", encoding="utf-8") as f:
                    print(f.read())
            except Exception:
                print("Komut kaydı bulunamadı.")
        elif kl == "kapat" or kl == "çık" or kl == "exit":
            print("Ege.exe kapanıyor. Görüşürüz!")
            sys.exit(0)
        else:
            print("Bilinmeyen komut. 'yardım' yaz.")
    except Exception:
        # don't show traceback -> show friendly error screen
        hata_ekrani()

# -------------------------
# Help text
# -------------------------
def print_help():
    help_text = """
Kullanılabilir komutlar (örnekler):
- merhaba
- saat kaç
- bugün günlerden ne
- yardım
- logo
- yükleniyor
- güncelle
- ege özel
- xox
- şifre kır
- hesap makinesi / hesap
- wiki <konu>
- not ekle [metin]
- notları göster
- not sil <numara>
- hatırlatıcı ekle
- hatırlatıcıları göster
- dosya listele
- dosya oluştur
- dosya sil
- konuş <metin>    (TTS varsa)
- komut geçmişi / log
- kapat / çık / exit
"""
    print(help_text)

# -------------------------
# Program entrypoint
# -------------------------
def start_reminder_thread():
    t = threading.Thread(target=reminder_worker, daemon=True)
    t.start()

def main():
    # set default username if missing
    if "kullanici_adi" not in ayarlar or not ayarlar["kullanici_adi"]:
        isim = input("Merhaba! İsmin ne? ").strip()
        ayarlar["kullanici_adi"] = isim
        save_settings(ayarlar)

    # show animated logo
    animasyonlu_logo(wait=0.08)

    # start reminder thread
    start_reminder_thread()

    print("Ege.exe v9 çalışıyor. Yardım için 'yardım' yaz.")
    while True:
        try:
            cmd = input(">>> ").strip()
            if not cmd:
                continue
            ege_handle(cmd)
        except KeyboardInterrupt:
            print("\n(CTRL+C) Programdan çıkılıyor.")
            sys.exit(0)
        except Exception:
            hata_ekrani()

if __name__ == "__main__":
    main()
