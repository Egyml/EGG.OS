import os
import time

görevler = []

def ege_yanitla(komut):
    komut = komut.lower()

    if komut == "yardım":
        print("""
Komutlar:
- yardım
- motivasyon ver
- uzay hakkında bilgi ver
- görev yaz
- görevleri göster
- bilgisayarı kapat
- temizle
- çık
        """)
    elif komut == "motivasyon ver":
        print("Hiçbir yıldız, ona ulaşmaya cesaret etmeyene parlamaz. Devam et!")
    elif komut == "uzay hakkında bilgi ver":
        print("Jüpiter o kadar büyük ki içine 1300 tane Dünya sığar!")
    elif komut == "görev yaz":
        görev = input("Görevi yaz: ")
        görevler.append(görev)
        print("Görev eklendi.")
    elif komut == "görevleri göster":
        if görevler:
            for i, g in enumerate(görevler, 1):
                print(f"{i}. {g}")
        else:
            print("Henüz hiç görev eklenmedi.")
    elif komut == "bilgisayarı kapat":
        onay = input("Gerçekten kapatılsın mı? (evet/hayır): ")
        if onay.lower() == "evet":
            os.system("shutdown /s /t 1")
    elif komut == "temizle":
        os.system("cls" if os.name == "nt" else "clear")
    elif komut == "çık":
        print("Görüşmek üzere, Ege!")
        exit()
    else:
        print("Bu komutu anlayamadım. 'yardım' yazabilirsin.")

print("Merhaba! Ben Ege.exe - kişisel yardımcın.\nKomut bekliyorum...")

while True:
    komut = input("> ")
    ege_yanitla(komut)
