import os
import time
import random

görevler = []

def yükleniyor(animasyon_metni="Yükleniyor"):
    for i in range(0, 101, random.randint(5, 15)):
        print(f"{animasyon_metni}... %{i}", end="\r")
        time.sleep(0.2)
    print(f"{animasyon_metni}... %100 ✅")
    time.sleep(0.5)

def ege_yanitla(komut):
    komut = komut.lower()

    if komut == "yardım":
        yükleniyor("Komut listesi alınıyor")
        print("""
Komutlar:
- yardım
- motivasyon ver
- uzay hakkında bilgi ver
- görev yaz
- görevleri göster
- görev sil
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

print("💻 Merhaba! Ben Ege.exe - Kişisel yardımcın.\nKomut bekliyorum...")

while True:
    komut = input("> ")
    ege_yanitla(komut)
