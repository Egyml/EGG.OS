# ege_v5.py
import os
import time
import random
import json
import sys
from datetime import datetime

# optional: wikipedia (gerçek veri)
try:
    import wikipedia
    wikipedia.set_lang("tr")
    WIKI_OK = True
except Exception:
    WIKI_OK = False

VERSIYON = "v5"
GÖREV_DOSYA = "ege_gorevler.json"

# --------------------------
# Yardımcı: görevleri dosyaya kaydet/oku
# --------------------------
def gorevleri_yukle():
    if os.path.exists(GÖREV_DOSYA):
        try:
            with open(GÖREV_DOSYA, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []

def gorevleri_kaydet(gorevler):
    try:
        with open(GÖREV_DOSYA, "w", encoding="utf-8") as f:
            json.dump(gorevler, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print("Görevler kaydedilemedi:", e)

gorevler = gorevleri_yukle()

# --------------------------
# Yükleniyor animasyonu (görsel)
# --------------------------
def yukleniyor(animasyon_metni="Yükleniyor", hiz=0.12):
    # rastgele adımlarla görsel ilerleme
    for pct in range(0, 101, random.randint(6, 18)):
        print(f"{animasyon_metni}... %{pct:3}", end="\r", flush=True)
        time.sleep(hiz)
    print(f"{animasyon_metni}... %100 ✅")
    time.sleep(0.35)

# --------------------------
# Gerçek internet: Wikipedia özeti (Türkçe öncelikli, fallback İngilizce)
# --------------------------
def wiki_ozet(konu, sentences=3):
    if not WIKI_OK:
        return "Wikipedia modülü yüklü değil. 'pip install wikipedia' çalıştırıp tekrar dene."
    try:
        # kullanıcı çok kısa konu verdiyse engelle
        if not konu.strip():
            return "Lütfen bir konu gir: wiki <konu>"
        # wikipedia summary
        özet = wikipedia.summary(konu, sentences=sentences, auto_suggest=False, redirect=True)
        return özet
    except wikipedia.exceptions.DisambiguationError as e:
        return f"Bu konuda birden fazla sonuç var: {e.options[:6]}..."
    except wikipedia.exceptions.PageError:
        # fallback english
        try:
            wikipedia.set_lang("en")
            özet = wikipedia.summary(konu, sentences=sentences, auto_suggest=False, redirect=True)
            wikipedia.set_lang("tr")
            return özet + "\n(İngilizce kaynak)"
        except Exception:
            wikipedia.set_lang("tr")
            return "Wikipedia'da bu konu bulunamadı."
    except Exception as e:
        return f"Wikipedia isteğinde hata: {e}"

# --------------------------
# Harf-harf şifre kırma simülasyonu (yaklaşık toplam_sure saniye)
# --------------------------
def sifre_kirma_simulasyon(toplam_sure=30, hedef_sifre="Ege@2022"):
    """
    TAMAMEN simülasyon. Gerçek sistemlere deneme yapmaz.
    Her pozisyon için karakterleri dener; doğru karakter ekranda sabitlenir.
    Toplam işlem yaklaşık `toplam_sure` saniye sürmeye çalışır.
    """
    karakterler = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#!$%&"
    bulunan = ["_" for _ in hedef_sifre]

    print("\n!! UYARI: Bu bir SIMÜLASYONDUR. Gerçek kırma yapılmaz !!\n")
    time.sleep(0.6)
    yukleniyor("Simülasyon hazırlanıyor", hiz=0.06)

    n = len(hedef_sifre)
    harf_sure = toplam_sure / max(1, n)

    start_all = time.time()
    for i in range(n):
        start = time.time()
        revealed = False

        # Bu döngü: her harf için harf_sure süresince karakterleri tekrar tekrar dener
        while time.time() - start < harf_sure:
            for ch in karakterler:
                bulunan[i] = ch
                # gösterimi temiz ve yatay yap
                sys.stdout.write("\rBulunan: " + "".join(bulunan))
                sys.stdout.flush()
                # küçük bekleme, animasyon hızı
                time.sleep(0.02)

                # Eğer ch hedef karakteryle eşleştiyse, yapay olarak sabitle (gerçek yaşamda bulmuş gibi)
                # Burada doğru karakter çok erken çıkarsa da kabul ediliyor; ama sürenin büyük kısmı geçebilir.
                if ch == hedef_sifre[i]:
                    bulunan[i] = ch
                    sys.stdout.write("\rBulunan: " + "".join(bulunan) + "\n")
                    sys.stdout.flush()
                    revealed = True
                    # küçük bekleme, sonra sonraki harfe geç
                    time.sleep(0.25)
                    break
            if revealed:
                break

        # Eğer süre bitti ve doğru karakter henüz bulunmadıysa, simülasyonun sonunda doğruyu koy
        if not revealed:
            bulunan[i] = hedef_sifre[i]
            sys.stdout.write("\rBulunan: " + "".join(bulunan) + "\n")
            sys.stdout.flush()
            time.sleep(0.25)

    # toplam sürenin biraz alt/üst olmasını normal kabul et
    gecen = time.time() - start_all
    kalan = toplam_sure - gecen
    if kalan > 0:
        # kalan zamanı küçük bir "son doğrulama" animasyonuna ayır
        for j in range(3):
            sys.stdout.write("\rDoğrulanıyor" + "." * (j+1) + "   ")
            sys.stdout.flush()
            time.sleep(min(0.25, kalan/4))
    print("\n\n✅ Şifre bulundu (SIMÜLASYON):", "".join(bulunan), "\n")

# --------------------------
# XOX oyunu (terminal)
# --------------------------
def xox_oyunu():
    board = [" " for _ in range(9)]
    def goster():
        print(f"""
 {board[0]} | {board[1]} | {board[2]}
---+---+---
 {board[3]} | {board[4]} | {board[5]}
---+---+---
 {board[6]} | {board[7]} | {board[8]}
        """)
    def kazanma(kim):
        kombolar = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]
        for c in kombolar:
            if board[c[0]] == board[c[1]] == board[c[2]] == kim:
                return True
        return False
    def berabere():
        return " " not in board

    sıra = "X"
    while True:
        goster()
        hamle = input(f"{sıra} için pozisyon (1-9) veya 'çık': ")
        if hamle.lower() == "çık":
            break
        if not hamle.isdigit() or not (1 <= int(hamle) <= 9):
            print("Geçersiz giriş.")
            continue
        poz = int(hamle) - 1
        if board[poz] != " ":
            print("Burası dolu!")
            continue
        board[poz] = sıra
        if kazanma(sıra):
            goster()
            print(f"{sıra} kazandı! 🎉")
            break
        if berabere():
            goster()
            print("Berabere!")
            break
        sıra = "O" if sıra == "X" else "X"

# --------------------------
# Ana komut işleyici
# --------------------------
def ege_yanitla(komut):
    komut = komut.strip()
    k = komut.lower()

    if k == "yardım":
        yukleniyor("Komut listesi hazırlanıyor", hiz=0.05)
        print(f"""
Komutlar:
- yardım
- motivasyon ver
- uzay hakkında bilgi ver
- görev yaz
- görevleri göster
- görev sil
- sen kimsin?
- bu hangi versiyonun?
- saat kaç?
- bugün günlerden ne?
- xox
- wiki <konu>
- şifre kır
- görevleri temizle
- temizle
- çık
        """)
    elif k == "motivasyon ver":
        yukleniyor("Motivasyon hazırlanıyor", hiz=0.04)
        sozler = [
            "Hiçbir yıldız, ona ulaşmaya cesaret etmeyene parlamaz!",
            "Başarının sırrı, başlamaktır!",
            "Her gün küçük adımlar, büyük hayaller için."
        ]
        print(random.choice(sozler))
    elif k.startswith("wiki "):
        konu = komut[5:].strip()
        yukleniyor("İnternetten özet alınıyor", hiz=0.04)
        print(wiki_ozet(konu, sentences=3))
    elif k == "uzay hakkında bilgi ver":
        yukleniyor("Uzay verileri toplanıyor", hiz=0.05)
        bilgiler = [
            "Jüpiter o kadar büyük ki içine 1300 tane Dünya sığar!",
            "Venüs, Güneş Sistemi'ndeki en sıcak gezegendir.",
            "Satürn'ün halkaları tamamen buz ve taş parçalarından oluşur."
        ]
        print(random.choice(bilgiler))
    elif k == "görev yaz":
        gorev = input("Görevi yaz: ").strip()
        if gorev:
            yukleniyor("Görev kaydediliyor", hiz=0.04)
            gorevler.append(gorev)
            gorevleri_kaydet(gorevler)
            print(f"'{gorev}' görevi eklendi.")
        else:
            print("Boş görev eklenemez.")
    elif k == "görevleri göster":
        yukleniyor("Görevler yükleniyor", hiz=0.04)
        if gorevler:
            for i, g in enumerate(gorevler, 1):
                print(f"{i}. {g}")
        else:
            print("Henüz görev yok.")
    elif k == "görev sil":
        if not gorevler:
            print("Silinecek görev yok.")
            return
        yukleniyor("Görev listesi hazırlanıyor", hiz=0.04)
        for i, g in enumerate(gorevler, 1):
            print(f"{i}. {g}")
        try:
            num = int(input("Silmek istediğin görevin numarası: "))
            if 1 <= num <= len(gorevler):
                yukleniyor("Görev siliniyor", hiz=0.03)
                silinen = gorevler.pop(num-1)
                gorevleri_kaydet(gorevler)
                print(f"'{silinen}' silindi.")
            else:
                print("Geçersiz numara.")
        except ValueError:
            print("Sayı gir.")
    elif k == "görevleri temizle":
        onay = input("Tüm görevleri silmek istiyor musun? (evet/hayır): ")
        if onay.lower() == "evet":
            gorevler.clear()
            gorevleri_kaydet(gorevler)
            print("Tüm görevler silindi.")
    elif k == "sen kimsin?":
        yukleniyor("Kendimi tanıtıyorum", hiz=0.04)
        print("Ben Ege.exe — senin kişisel asistanın. Uzay aşığı, motive edici ve komutlarını beklerim 🚀")
    elif k == "bu hangi versiyonun?":
        print(f"Şu an {VERSIYON} sürümündeyim.")
    elif k == "saat kaç?":
        print("Şu an saat:", datetime.now().strftime("%H:%M:%S"))
    elif k == "bugün günlerden ne?" or k == "bugün günlerden ne":
        print("Bugün:", datetime.now().strftime("%A, %d %B %Y"))
    elif k == "xox":
        yukleniyor("XOX başlatılıyor", hiz=0.04)
        xox_oyunu()
    elif k == "şifre kır" or k == "sifre kir":
        # 30 saniyelik, harf-harf animasyon
        sifre_kirma_simulasyon(toplam_sure=30, hedef_sifre="Qf7zL8u@Wn3!bRx9#Vm2Yk^Hs4pGt6e*Jc")
    elif k == "temizle":
        yukleniyor("Ekran temizleniyor", hiz=0.03)
        os.system("cls" if os.name == "nt" else "clear")
    elif k == "çık" or k == "exit":
        yukleniyor("Program kapatılıyor", hiz=0.04)
        print("Görüşürüz, Ege!")
        sys.exit(0)
    else:
        print("Bu komutu anlayamadım. 'yardım' yaz.")

# --------------------------
# Başlat
# --------------------------
if __name__ == "__main__":
    print(f"💻 Merhaba! Ben Ege.exe {VERSIYON} - Kişisel yardımcın.\nKomut bekliyorum...")
    if not WIKI_OK:
        print("Not: 'wikipedia' kütüphanesi yüklenmemiş. Wikipedia komutu çalışmayabilir.")
        print("Kurmak için: pip install wikipedia\n")
    while True:
        try:
            komut = input("> ")
            ege_yanitla(komut)
        except KeyboardInterrupt:
            print("\n(CTRL+C algılandı) Programdan çıkılıyor.")
            sys.exit(0)
