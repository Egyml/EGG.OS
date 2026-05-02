import os
import sys
import time
import random
import threading
import traceback
import json
import winsound
import webbrowser
from datetime import datetime

import ollama_service

try:
    import psutil
    import GPUtil
    import pyttsx3
    import wikipedia
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print("Gerekli modüller eksik! Aşağıdakileri kurmayı unutma:\npsutil GPUtil pyttsx3 wikipedia requests beautifulsoup4")

# Windows için msvcrt import etmek gerekiyor, diğer platformlarda bu modül yok
if os.name == "nt":
    import msvcrt

# Wikipedia modülü kontrolü
try:
    WIKI_OK = True
except NameError:
    WIKI_OK = False

COMMAND_LOG = "komut_log.txt"
hata_sayisi = 0
VERSION = "v13 AI Edition"

try:
    tts_engine = pyttsx3.init()
    TTS_OK = True
except Exception:
    TTS_OK = False

EGE_LOGO = [
"███████╗░██████╗░░██████╗░░░░░█████╗░░██████╗",
"██╔════╝██╔════╝░██╔════╝░░░░██╔══██╗██╔════╝",
"█████╗░░██║░░██╗░██║░░██╗░░░░██║░░██║╚█████╗░",
"██╔══╝░░██║░░╚██╗██║░░╚██╗░░░██║░░██║░╚═══██╗",
"███████╗╚██████╔╝╚██████╔╝██╗╚█████╔╝██████╔╝",
"╚══════╝░╚═════╝░░╚═════╝░╚═╝░╚════╝░╚═════╝░",
]

def log_command(komut):
    try:
        with open(COMMAND_LOG, "a", encoding="utf-8") as f:
            f.write(f"{datetime.now()} - {komut}\n")
    except:
        pass

def clear_screen():
    os.system("cls" if os.name=="nt" else "clear")

def konus(text):
    if TTS_OK:
        tts_engine.say(text)
        tts_engine.runAndWait()

def startup_sesi_cal():
    if os.name != "nt":
        return
    ses_yolu = os.path.join(os.path.dirname(os.path.abspath(__file__)), "startupsound.wav")
    try:
        winsound.PlaySound(ses_yolu, winsound.SND_FILENAME | winsound.SND_ASYNC)
    except RuntimeError:
        winsound.MessageBeep(winsound.MB_OK)

def animasyonlu_logo():
    clear_screen()
    for line in EGE_LOGO:
        print(line)
        time.sleep(0.12)
    print("\nHoş geldin! EGG.OS {}\n".format(VERSION))
    startup_sesi_cal()
    #if TTS_OK:
    #    konus("Ege exe ye hoş geldin.")

def saat_ve_tarih():
    now = datetime.now()
    saat = now.strftime("%H:%M:%S")
    tarih = now.strftime("%d.%m.%Y")
    return saat, tarih

def motiva_mesaji():
    mesajlar = [
        "Bugün harika bir gün!",
        "Başarı azimle gelir.",
        "Hayallerinin peşinden git!",
        "EGG.OS seninle!",
        "Her zorluk bir fırsattır.",
    ]
    return random.choice(mesajlar)

def sesli_bildirim(text):
    if TTS_OK:
        konus(text)

def eBrowser_ara(sorgu):
    print(f"eBrowser ile '{sorgu}' aranıyor...\n")
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36"
    }
    url = f"https://www.google.com/search?q={sorgu.replace(' ', '+')}"
    try:
        res = requests.get(url, headers=headers)
        res.raise_for_status()
        soup = BeautifulSoup(res.text, "html.parser")
        results = soup.select('div.tF2Cxc')
        if not results:
            print("Sonuç bulunamadı.")
            return
        for i, result in enumerate(results[:5], 1):
            baslik = result.select_one('h3')
            aciklama = result.select_one('.VwiC3b')
            if baslik and aciklama:
                print(f"{i}. {baslik.get_text()}")
                print(f"   {aciklama.get_text()}\n")
    except Exception as e:
        print("Arama sırasında hata oluştu:", e)

def wikipedia_ozet(konu):
    if not WIKI_OK:
        print("Wikipedia modülü yüklü değil veya internet yok.")
        return
    try:
        özet = wikipedia.summary(konu, sentences=2)
        print(f"Wikipedia - {konu}:\n{özet}\n")
    except Exception as e:
        print("Wikipedia'da arama yapılamadı:", e)

def hata_ekrani():
    global hata_sayisi
    #clear_screen()

    

    print("Oops! EGG.OS hata verdi.\n")
    print("1) Yeniden Başlat")
    print("2) Kapat")
    print("3) Yardım")
    secim = input("Seçiminiz: ").strip()
    if secim == "1":
        hata_sayisi = 0
        main()
    elif secim == "2":
        print("Program kapatılıyor...")
        sys.exit()
    elif secim == "3":
        clear_screen()
        print("2025 - Tüm Hakları Saklıdır.")
        print("Destek için: +90 551 058 4380 numarasını arayın.\n")
        input("Devam etmek için Enter'a basın...")
        hata_ekrani()
    else:
        print("Geçersiz seçim. Ana menüye dönülüyor.")
        time.sleep(1)
        hata_ekrani()

def syntax_kontrol(dosya):
    try:
        with open(dosya, "r", encoding="utf-8") as f:
            kod = f.read()
        compile(kod, dosya, 'exec')
        return True
    except Exception as e:
        print(f"Syntax Hatası: {e}")
        return False

def update_kontrol():
    clear_screen()
    print("Doğrulama yapılıyor...")
    dosya = sys.argv[0]
    if syntax_kontrol(dosya):
        print("Doğrulama başarılı! EGG.OS kullanıma hazır.")
        sesli_bildirim("Doğrulama başarılı! EGG.OS kullanıma hazır.")
    else:
        print("Doğrulama başarısız! Kodda sorunlar var.")
        sesli_bildirim("Doğrulama başarısız!")

def sistem_monitörü():
    clear_screen()
    print("Sistem Monitörü Başlatıldı. Çıkmak için 'q' basınız.\n")
    try:
        while True:
            cpu = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory().percent
            gpus = GPUtil.getGPUs()
            gpu = gpus[0].load*100 if gpus else 0
            print(f"\rCPU: {cpu:5.1f}% | RAM: {ram:5.1f}% | GPU: {gpu:5.1f}%", end="")

            if os.name == "nt":
                if msvcrt.kbhit():
                    key = msvcrt.getch().decode('utf-8').lower()
                    if key == 'q':
                        break
            else:
                # Linux/macOS için Ctrl+C ile çıkış yapılabilir
                pass
    except KeyboardInterrupt:
        pass
    print("\nMonitörden çıkıldı.")
    time.sleep(1)

def komut_gecmisi_goster():
    clear_screen()
    print("Komut Geçmişi:\n")
    try:
        with open(COMMAND_LOG, "r", encoding="utf-8") as f:
            print(f.read())
    except:
        print("Henüz komut geçmişi yok.")
    input("\nDevam etmek için Enter'a basın...")

def görev_yöneticisi_taklidi():
    clear_screen()
    sahte_programlar = [
        "chrome.exe", "python.exe", "spotify.exe", "discord.exe",
        "explorer.exe", "notepad.exe", "vscode.exe", "game.exe"
    ]
    print("Görev Yöneticisi - Aktif Uygulamalar:\n")
    for prg in sahte_programlar:
        print(f" - {prg}")
        time.sleep(0.3)
    print("\nUygulamayı kapatmak için 'taskkill <program>' yazın, çıkmak için 'q'.")
    while True:
        komut = input(">")
        if komut == "q":
            break
        elif komut.startswith("taskkill "):
            isim = komut[9:].strip()
            if isim in sahte_programlar:
                print(f"{isim} kapatıldı.")
                sahte_programlar.remove(isim)
            else:
                print(f"{isim} bulunamadı.")
        else:
            print("Bilinmeyen komut.")
    print("Görev yöneticisinden çıkılıyor...")
    time.sleep(1)

def araba_oyunu():
    import random
    import time
    import os
    import sys

    yol_genisligi = 20
    arac_pos = yol_genisligi // 2
    skor = 0
    engeller = []
    hiz = 1

    def clear():
        os.system("cls" if os.name=="nt" else "clear")

    def ekran_ciz():
        clear()
        print("Araba Oyunu - 'a' sola, 'd' sağa, 'q' çıkış")
        print("-" * (yol_genisligi + 2))
        for i in range(10):
            if i < len(engeller):
                satir = [" "] * yol_genisligi
                if engeller[i] is not None:
                    satir[engeller[i]] = "X"
            else:
                satir = [" "] * yol_genisligi
            if i == 9:
                satir[arac_pos] = "A"
            print("|" + "".join(satir) + "|")
        print("-" * (yol_genisligi + 2))
        print(f"Skor: {skor}")

    if os.name == "nt":
        import msvcrt

        def get_key():
            while True:
                if msvcrt.kbhit():
                    key = msvcrt.getch().decode("utf-8").lower()
                    return key
    else:
        def get_key():
            key = input("Komut (a/d/q): ").lower()
            return key[0] if key else ""

    try:
        while True:
            if random.random() < 0.3:
                engeller.insert(0, random.randint(0, yol_genisligi - 1))
            else:
                engeller.insert(0, None)
            if len(engeller) > 10:
                engeller.pop()
            ekran_ciz()

            if engeller[-1] == arac_pos:
                print("Çarpışma! Oyun bitti.")
                break

            print("Komut: ", end="", flush=True)
            key = get_key()
            if key == "a" and arac_pos > 0:
                arac_pos -= 1
            elif key == "d" and arac_pos < yol_genisligi - 1:
                arac_pos += 1
            elif key == "q":
                print("Oyundan çıkılıyor...")
                break
            skor += 1
            time.sleep(hiz)
    except KeyboardInterrupt:
        print("\nOyundan çıkıldı.")
    input("Devam etmek için Enter'a basın...")

def hesap_makinesi():
    clear_screen()
    print("Hesap Makinesi (çıkmak için q yaz)\n")
    while True:
        expr = input("İşlem: ")
        if expr.lower() == "q":
            break
        try:
            sonuc = eval(expr)
            print("Sonuç:", sonuc)
        except Exception as e:
            print("Hatalı işlem:", e)
    print("Hesap makinesinden çıkılıyor...")
    time.sleep(1)

def sifre_kirma():
    clear_screen()
    print("Şifre Kırıcı Başladı (tahmini)...\n")
    hedef_sifre = "EGG.OS2026"
    denenen = [""] * len(hedef_sifre)
    karakterler = "abcdefghij.klmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%&*"
    for i in range(len(hedef_sifre)):
        for k in karakterler:
            denenen[i] = k
            print("Şifre tahmini: " + "".join(denenen), end="\r")
            time.sleep(0.15)
            if k == hedef_sifre[i]:
                break
    print("\nŞifre bulundu:", hedef_sifre)
    input("Devam etmek için Enter'a basın...")

def xox_oyunu():
    clear_screen()
    print("XOX Oyunu - Başlamadan önce seç:\n1) İnsan vs İnsan\n2) İnsan vs AI\n")
    secim = input("Seçiminiz: ")
    oyuncu1 = "X"
    oyuncu2 = "O"
    tahta = [" "] * 9

    def tahta_yaz():
        print(f"""
 {tahta[0]} | {tahta[1]} | {tahta[2]}
---+---+---
 {tahta[3]} | {tahta[4]} | {tahta[5]}
---+---+---
 {tahta[6]} | {tahta[7]} | {tahta[8]}
""")

    def kazanan(k):
        kazanma_kosullari = [
            (0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)
        ]
        for a,b,c in kazanma_kosullari:
            if tahta[a] == tahta[b] == tahta[c] == k:
                return True
        return False

    def hamle_yap(p, i):
        if tahta[i] == " ":
            tahta[i] = p
            return True
        return False

    def ai_hamle():
        # Basit AI: Öncelikle kazanabilir mi diye bakar, sonra engeller
        for i in range(9):
            if tahta[i] == " ":
                tahta[i] = oyuncu2
                if kazanan(oyuncu2):
                    return i
                tahta[i] = " "
        for i in range(9):
            if tahta[i] == " ":
                tahta[i] = oyuncu1
                if kazanan(oyuncu1):
                    tahta[i] = " "
                    return i
                tahta[i] = " "
        # Orta pozisyon boşsa al
        if tahta[4] == " ":
            return 4
        # Köşeler boşsa al
        for i in [0,2,6,8]:
            if tahta[i] == " ":
                return i
        # Diğer boş alan
        for i in range(9):
            if tahta[i] == " ":
                return i
        return -1

    if secim == "2":
        while True:
            clear_screen()
            tahta_yaz()
            print("Sıra X (İnsan)")
            try:
                idx = int(input("Hamle (0-8): "))
            except:
                print("Hatalı giriş!")
                time.sleep(1)
                continue
            if idx < 0 or idx > 8 or not hamle_yap(oyuncu1, idx):
                print("Geçersiz hamle!")
                time.sleep(1)
                continue
            if kazanan(oyuncu1):
                clear_screen()
                tahta_yaz()
                print("Tebrikler, kazandınız!")
                input("Devam etmek için Enter'a basın...")
                break
            ai_idx = ai_hamle()
            if ai_idx == -1:
                print("Berabere!")
                input("Devam etmek için Enter'a basın...")
                break
            hamle_yap(oyuncu2, ai_idx)
            if kazanan(oyuncu2):
                clear_screen()
                tahta_yaz()
                print("Kaybettiniz!")
                input("Devam etmek için Enter'a basın...")
                break
    else:
        while True:
            clear_screen()
            tahta_yaz()
            print("Sıra X")
            try:
                idx = int(input("Hamle (0-8): "))
            except:
                print("Hatalı giriş!")
                time.sleep(1)
                continue
            if idx < 0 or idx > 8 or not hamle_yap("X", idx):
                print("Geçersiz hamle!")
                time.sleep(1)
                continue
            if kazanan("X"):
                clear_screen()
                tahta_yaz()
                print("X Kazandı!")
                input("Devam etmek için Enter'a basın...")
                break
            clear_screen()
            tahta_yaz()
            print("Sıra O")
            try:
                idx = int(input("Hamle (0-8): "))
            except:
                print("Hatalı giriş!")
                time.sleep(1)
                continue
            if idx < 0 or idx > 8 or not hamle_yap("O", idx):
                print("Geçersiz hamle!")
                time.sleep(1)
                continue
            if kazanan("O"):
                clear_screen()
                tahta_yaz()
                print("O Kazandı!")
                input("Devam etmek için Enter'a basın...")
                break

def yardim_metni():
    print("""
EGG.OS Komut Listesi:

- ai modu         : Sabit model secimi ile yapay zeka sohbeti baslatir.(Deneysel özelliktir. yapay zeka hata yapabilir.)
- saat             : Şu anki saati gösterir.
- gün              : Bugünün hangi gün olduğunu söyler.
- motivasyon       : Sana motivasyon mesajı verir.
- wikipedia <konu> : Wikipedia'dan konu özeti getirir.
- ebrowser <sorgu> : Google araması yapar (terminal içi).
- şifre kır        : Tahmini şifre kırma simülasyonu yapar.
- monitör          : CPU, RAM, GPU kullanımını gösterir.
- komut geçmişi    : Önceki komutları gösterir.
- görev yöneticisi : Sahte görev yöneticisi taklidi.
- araba oyunu      : Basit ASCII araba oyunu.
- xox              : Yapay zeka ile veya bir arkadaşınla XOX oynarsın
- hesap makinesi   : Basit hesap makinesi.
- update           : Kodda syntax kontrolü yapar.
- exit / quit      : Programı kapatır.
- yardım / help    : Bu yardım metnini gösterir.

Hata ekranında destek için +90 551 058 4380 numarasını arayın.
""")

def main():
    global hata_sayisi, VERSION

    animasyonlu_logo()
    print(f"EGG.OS {VERSION} hazır.\n")

    while True:
        try:
            saat, tarih = saat_ve_tarih()
            komut = input(f"EGG.OS [{saat}]> ").strip()
            log_command(komut)

            if komut.lower() in ["exit", "quit", "kapat"]:
                print("EGG.OS kapanıyor...")
                break

            elif komut.lower() == "saat":
                print("Saat:", saat)
                print("Tarih:", tarih)

            elif komut.lower() == "gün":
                print("Bugün günlerden:", datetime.now().strftime("%A"))

            elif komut.lower() == "motivasyon":
                print(motiva_mesaji())

            elif komut.lower() in ["yardım", "help"]:
                yardim_metni()

            elif komut.lower().startswith("wikipedia "):
                konu = komut[10:].strip()
                wikipedia_ozet(konu)

            elif komut.lower().startswith("ebrowser "):
                sorgu = komut[8:].strip()
                eBrowser_ara(sorgu)

            elif komut.lower() == "şifre kır":
                sifre_kirma()

            elif komut.lower() == "monitör":
                sistem_monitörü()

            elif komut.lower() == "komut geçmişi":
                komut_gecmisi_goster()

            elif komut.lower() == "görev yöneticisi":
                görev_yöneticisi_taklidi()

            elif komut.lower() == "xox":
                xox_oyunu()
            
            elif komut.lower() == "ai modu":
                ollama_service.chat()

            elif komut.lower() == "araba oyunu":
                araba_oyunu()

            elif komut.lower() == "hesap makinesi":
                hesap_makinesi()

            elif komut.lower() == "update":
                update_kontrol()

            else:
                print("Bilinmeyen komut. Yardım için 'yardım' veya 'help' yazın.")
                hata_sayisi += 1
                if hata_sayisi >= 75:
                    print("Hmm, görünüşe göre EGG.OS hata vermeye devam ediyor.")
                    print("Lütfen kodu kapatmayın ve hemen +90 551 058 4380 numarasını arayın.")
                    sesli_bildirim("Program hata verdi. Destek için numarayı arayın.")
                    hata_sayisi = 0

        except Exception as e:
            print("Beklenmedik bir hata oluştu:", e)
            traceback.print_exc()
            hata_sayisi += 1
            hata_ekrani()

if __name__ == "__main__":
    main()
