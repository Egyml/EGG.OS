import os
import time
import random
from datetime import datetime

VERSIYON = "v4"
görevler = []

def yükleniyor(animasyon_metni="Yükleniyor"):
    for i in range(0, 101, random.randint(5, 15)):
        print(f"{animasyon_metni}... %{i}", end="\r")
        time.sleep(0.2)
    print(f"{animasyon_metni}... %100 ✅")
    time.sleep(0.5)

def sahte_internet_bilgi():
    yükleniyor("İnternete bağlanılıyor")
    time.sleep(1)
    print("🔍 Bilgi aranıyor...")
    time.sleep(2)
    bilgiler = [
        "Güneş'in yüzey sıcaklığı yaklaşık 5500°C'dir.",
        "Balinalar memelidir, balık değildir.",
        "Türkiye'nin başkenti Ankara'dır.",
        "Everest Dağı'nın yüksekliği 8848 metredir.",
        "Kediler günde ortalama 12-16 saat uyur."
    ]
    print(random.choice(bilgiler))

def sifre_kirma_simulasyon():
    doğru_şifre = "Ege@2022"
    karakterler = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#!$%&"
    print("🔓 Şifre kırma başlatıldı...")
    başlangıç_zaman = time.time()
    while True:
        deneme = "".join(random.choice(karakterler) for _ in range(random.randint(6, 12)))
        print(f"Denemek: {deneme}", end="\r")
        time.sleep(0.05)
        if time.time() - başlangıç_zaman > 30:  # 30 saniye bekler
            break
    print("\n✅ Şifre bulundu:", doğru_şifre)

def xox_oyunu():
    board = [" " for _ in range(9)]
    
    def göster():
        print(f"""
 {board[0]} | {board[1]} | {board[2]}
---+---+---
 {board[3]} | {board[4]} | {board[5]}
---+---+---
 {board[6]} | {board[7]} | {board[8]}
        """)
    
    def kazanma(kim):
        kazan_kombolar = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]
        for combo in kazan_kombolar:
            if board[combo[0]] == board[combo[1]] == board[combo[2]] == kim:
                return True
        return False
    
    def berabere():
        return " " not in board

    sıra = "X"
    while True:
        göster()
        hamle = input(f"{sıra} için pozisyon (1-9): ")
        if not hamle.isdigit() or int(hamle) < 1 or int(hamle) > 9:
            print("Geçersiz giriş.")
            continue
        poz = int(hamle) - 1
        if board[poz] != " ":
            print("Burası dolu!")
            continue
        board[poz] = sıra
        
        if kazanma(sıra):
            göster()
            print(f"{sıra} kazandı! 🎉")
            break
        if berabere():
            göster()
            print("Berabere!")
            break
        
        sıra = "O" if sıra == "X" else "X"

def ege_yanitla(komut):
    komut = komut.lower()

    if komut == "yardım":
        yükleniyor("Komut listesi alınıyor")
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
- internetten bilgi al
- şifre kır
- bilgisayarı kapat
- temizle
- çık
        """)
    elif komut == "motivasyon ver":
        yükleniyor("Motivasyon hazırlanıyor")
        sözler = [
            "Hiçbir yıldız, ona ulaşmaya cesaret etmeyene parlamaz!",
            "Başarının sırrı, başlamaktır!",
            "Her gün küçük adımlar, büyük hayaller için."
        ]
        print(random.choice(sözler))
    elif komut == "uzay hakkında bilgi ver":
        yükleniyor("Uzay verileri toplanıyor")
        bilgiler = [
            "Jüpiter o kadar büyük ki içine 1300 tane Dünya sığar!",
            "Venüs, Güneş Sistemi'ndeki en sıcak gezegendir.",
            "Satürn'ün halkaları tamamen buz ve taş parçalarından oluşur."
        ]
        print(random.choice(bilgiler))
    elif komut == "görev yaz":
        görev = input("Görevi yaz: ")
        yükleniyor("Görev ekleniyor")
        görevler.append(görev)
        print(f"'{görev}' görevi eklendi.")
    elif komut == "görevleri göster":
        yükleniyor("Görev listesi yükleniyor")
        if görevler:
            for i, g in enumerate(görevler, 1):
                print(f"{i}. {g}")
        else:
            print("Henüz hiç görev eklenmedi.")
    elif komut == "görev sil":
        if not görevler:
            print("Silinecek görev yok.")
            return
        yükleniyor("Görev listesi yükleniyor")
        for i, g in enumerate(görevler, 1):
            print(f"{i}. {g}")
        try:
            numara = int(input("Silmek istediğin görevin numarası: "))
            if 1 <= numara <= len(görevler):
                yükleniyor("Görev siliniyor")
                silinen = görevler.pop(numara - 1)
                print(f"'{silinen}' görevi silindi.")
            else:
                print("Geçersiz görev numarası.")
        except ValueError:
            print("Lütfen sayı gir.")
    elif komut == "sen kimsin?":
        yükleniyor("Bilgi yükleniyor")
        print("Ben Ege.exe, senin kişisel asistanın. Komutlarını beklerim 🚀")
    elif komut == "bu hangi versiyonun?":
        print(f"Şu an {VERSIYON} sürümündeyim.")
    elif komut == "saat kaç?":
        print("Şu an saat:", datetime.now().strftime("%H:%M:%S"))
    elif komut == "bugün günlerden ne?":
        print("Bugün:", datetime.now().strftime("%A, %d %B %Y"))
    elif komut == "xox":
        yükleniyor("XOX oyunu başlatılıyor")
        xox_oyunu()
    elif komut == "internetten bilgi al":
        sahte_internet_bilgi()
    elif komut == "şifre kır":
        sifre_kirma_simulasyon()
    elif komut == "bilgisayarı kapat":
        onay = input("Gerçekten kapatılsın mı? (evet/hayır): ")
        if onay.lower() == "evet":
            yükleniyor("Bilgisayar kapatma işlemi başlatılıyor")
            os.system("shutdown /s /t 1")
    elif komut == "temizle":
        yükleniyor("Ekran temizleniyor")
        os.system("cls" if os.name == "nt" else "clear")
    elif komut == "çık":
        yükleniyor("Program kapatılıyor")
        print("Görüşmek üzere, Ege!")
        exit()
    else:
        print("Bu komutu anlayamadım. 'yardım' yazabilirsin.")

print(f"💻 Merhaba! Ben Ege.exe {VERSIYON} - Kişisel yardımcın.\nKomut bekliyorum...")

while True:
    komut = input("> ")
    ege_yanitla(komut)
