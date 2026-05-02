import os
import time
import json
import random
import threading
import sys
from datetime import datetime

# Dosyalar
AYAR_DOSYA = "ege_ayarlar.json"
NOT_DOSYA = "ege_notlar.json"
HATIRLATICI_DOSYA = "ege_hatirlatica.json"

# Renk kodları (terminal)
class renk:
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    ENDC = '\033[0m'

# Ayarları yükle/kaydet
def ayarlari_yukle():
    if os.path.exists(AYAR_DOSYA):
        with open(AYAR_DOSYA, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def ayarlari_kaydet(ayarlar):
    with open(AYAR_DOSYA, "w", encoding="utf-8") as f:
        json.dump(ayarlar, f, ensure_ascii=False, indent=2)

ayarlar = ayarlari_yukle()

# Kullanıcı adı al
def kullanici_adi_al():
    if "kullanici_adi" in ayarlar:
        return ayarlar["kullanici_adi"]
    else:
        isim = input("Merhaba! İsmin ne? ").strip()
        ayarlar["kullanici_adi"] = isim
        ayarlari_kaydet(ayarlar)
        return isim

kullanici_adi = kullanici_adi_al()

# Notlar
def notlari_yukle():
    if os.path.exists(NOT_DOSYA):
        with open(NOT_DOSYA, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def notlari_kaydet(notlar):
    with open(NOT_DOSYA, "w", encoding="utf-8") as f:
        json.dump(notlar, f, ensure_ascii=False, indent=2)

notlar = notlari_yukle()

def not_ekle(metin):
    notlar.append({"zaman": datetime.now().isoformat(), "metin": metin})
    notlari_kaydet(notlar)
    print(renk.OKGREEN + "Not eklendi." + renk.ENDC)

def notlari_goster():
    if not notlar:
        print("Hiç not yok.")
        return
    for i, n in enumerate(notlar, 1):
        zaman = datetime.fromisoformat(n["zaman"]).strftime("%Y-%m-%d %H:%M")
        print(f"{i}. [{zaman}] {n['metin']}")

def not_sil(num):
    if 1 <= num <= len(notlar):
        silinen = notlar.pop(num-1)
        notlari_kaydet(notlar)
        print(f"Not silindi: {silinen['metin']}")
    else:
        print("Geçersiz not numarası.")

# Hatırlatıcılar
def hatirlatilari_yukle():
    if os.path.exists(HATIRLATICI_DOSYA):
        with open(HATIRLATICI_DOSYA, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def hatirlatilari_kaydet(hatirlatilar):
    with open(HATIRLATICI_DOSYA, "w", encoding="utf-8") as f:
        json.dump(hatirlatilar, f, ensure_ascii=False, indent=2)

hatirlatilar = hatirlatilari_yukle()

def hatirlatici_ekle(zaman_str, mesaj):
    try:
        zaman = datetime.strptime(zaman_str, "%Y-%m-%d %H:%M")
        if zaman < datetime.now():
            print("Geçmiş bir zaman olamaz.")
            return
        hatirlatilar.append({"zaman": zaman_str, "mesaj": mesaj, "uyarildi": False})
        hatirlatilari_kaydet(hatirlatilar)
        print(renk.OKGREEN + "Hatırlatıcı eklendi." + renk.ENDC)
    except ValueError:
        print("Zaman formatı yanlış. Örnek: 2025-08-10 15:30")

def hatirlatici_kontrol():
    while True:
        simdi = datetime.now()
        degisti = False
        for h in hatirlatilar:
            if not h["uyarildi"]:
                zaman = datetime.strptime(h["zaman"], "%Y-%m-%d %H:%M")
                if simdi >= zaman:
                    print(renk.WARNING + f"\n⏰ Hatırlatıcı: {h['mesaj']}" + renk.ENDC)
                    h["uyarildi"] = True
                    degisti = True
        if degisti:
            hatirlatilari_kaydet(hatirlatilar)
        time.sleep(30)

# Dosya yönetimi
def dosya_listele(klasor):
    if not os.path.exists(klasor):
        print("Klasör bulunamadı:", klasor)
        return
    dosyalar = os.listdir(klasor)
    if not dosyalar:
        print("Klasör boş:", klasor)
        return
    print(f"{klasor} içindeki dosyalar:")
    for d in dosyalar:
        print("-", d)

def dosya_olustur(dosya_adi):
    if os.path.exists(dosya_adi):
        print("Dosya zaten var:", dosya_adi)
        return
    try:
        with open(dosya_adi, "w", encoding="utf-8") as f:
            f.write("")
        print("Dosya oluşturuldu:", dosya_adi)
    except Exception as e:
        print("Dosya oluşturulamadı:", e)

def dosya_sil(dosya_adi):
    if not os.path.exists(dosya_adi):
        print("Dosya bulunamadı:", dosya_adi)
        return
    try:
        os.remove(dosya_adi)
        print("Dosya silindi:", dosya_adi)
    except Exception as e:
        print("Dosya silinemedi:", e)

# XOX oyunu AI veya insan rakip seçimi ile
def xox_oyunu():
    print("XOX oyununa hoş geldin!")
    while True:
        secim = input("Rakip seç: 1) AI  2) İnsan  (1/2): ").strip()
        if secim == "1":
            rakip_ai = True
            break
        elif secim == "2":
            rakip_ai = False
            break
        else:
            print("Lütfen 1 veya 2 yaz.")

    tahta = [" "] * 9

    def tahta_yazdir():
        print()
        for i in range(3):
            print(" " + " | ".join(tahta[i*3:(i+1)*3]))
            if i < 2:
                print("---+---+---")
        print()

    def kazanma_kontrol(tahta, oyuncu):
        kazanma_kombinasyonlari = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]
        for combo in kazanma_kombinasyonlari:
            if all(tahta[i] == oyuncu for i in combo):
                return True
        return False

    def bos_hucreler(tahta):
        return [i for i, v in enumerate(tahta) if v == " "]

    oyuncu_sirasi = 0  # 0: X, 1: O
    print("X başlar!")

    while True:
        tahta_yazdir()
        if oyuncu_sirasi == 0:
            # X oyuncusu (insan)
            while True:
                try:
                    hamle = int(input("X için pozisyon (1-9): ")) - 1
                    if hamle in bos_hucreler(tahta):
                        tahta[hamle] = "X"
                        break
                    else:
                        print("Geçersiz hamle, tekrar dene.")
                except:
                    print("Lütfen 1 ile 9 arasında sayı gir.")
        else:
            # O oyuncusu
            if rakip_ai:
                print("AI düşünüyor...")
                time.sleep(1)
                hamle = random.choice(bos_hucreler(tahta))
                tahta[hamle] = "O"
                print(f"AI hamlesi: {hamle+1}")
            else:
                while True:
                    try:
                        hamle = int(input("O için pozisyon (1-9): ")) - 1
                        if hamle in bos_hucreler(tahta):
                            tahta[hamle] = "O"
                            break
                        else:
                            print("Geçersiz hamle, tekrar dene.")
                    except:
                        print("Lütfen 1 ile 9 arasında sayı gir.")

        # Kazanma kontrolü
        if kazanma_kontrol(tahta, "X"):
            tahta_yazdir()
            print("X kazandı! Tebrikler!")
            break
        if kazanma_kontrol(tahta, "O"):
            tahta_yazdir()
            print("O kazandı! Tebrikler!")
            break

        if not bos_hucreler(tahta):
            tahta_yazdir()
            print("Oyun berabere bitti.")
            break

        oyuncu_sirasi = 1 - oyuncu_sirasi

# Hata ekranı
def hata_ekrani():
    os.system("cls" if os.name == "nt" else "clear")  # Ekranı temizle
    while True:
        print("\nOops! Ege.exe hata verdi!")
        print("[1] Kapat")
        print("[2] Yeniden Başlat")
        print("[3] Yardım Al")
        secim = input("Seçiminiz (1/2/3): ").strip()
        if secim == "1":
            print("Program kapatılıyor...")
            sys.exit()
        elif secim == "2":
            print("Program yeniden başlatılıyor...\n")
            main()
        elif secim == "3":
            print("Yardım için +905510584380 numarasını arayınız")
            print("2025® Tüm hakları saklıdır")
        else:
            print("Lütfen 1, 2 veya 3 seç.")
            
# Ana komut işleyici
def ege_yanitla(komut):
    k = komut.lower().strip()
    if k == "yardım":
        print("""
Komutlar:
- yardım
- motivasyon ver
- uzay hakkında bilgi ver
- görev yaz
- görevleri göster
- görev sil
- görevleri temizle
- sen kimsin?
- bu hangi versiyonun?
- saat kaç?
- bugün günlerden ne?
- xox
- not al <metin>
- notları göster
- not sil <numara>
- hatırlatıcı ekle <YYYY-AA-GG SS:DD> <mesaj>
- dosya listele <klasör>
- dosya oluştur <dosya_adı>
- dosya sil <dosya_adı>
- temizle
- çık
        """)
    elif k == "motivasyon ver":
        print(random.choice([
            "Hiçbir yıldız, ona ulaşmaya cesaret etmeyene parlamaz!",
            "Başarının sırrı, başlamaktır!",
            "Her gün küçük adımlar, büyük hayaller için."
        ]))
    elif k == "uzay hakkında bilgi ver":
        print(random.choice([
            "Jüpiter o kadar büyük ki içine 1300 tane Dünya sığar!",
            "Venüs, Güneş Sistemi'ndeki en sıcak gezegendir.",
            "Satürn'ün halkaları tamamen buz ve taş parçalarından oluşur."
        ]))
    elif k == "sen kimsin?":
        print("Ben Ege.exe kişisel asistanım, versiyon 7!")
    elif k == "bu hangi versiyonun?":
        print("Bu versiyon 7.")
    elif k == "saat kaç?":
        print("Şu an saat:", datetime.now().strftime("%H:%M:%S"))
    elif k == "bugün günlerden ne?":
        print("Bugün günlerden:", datetime.now().strftime("%A"))
    elif k == "xox":
        xox_oyunu()
    elif k.startswith("not al "):
        metin = komut[7:].strip()
        not_ekle(metin)
    elif k == "notları göster":
        notlari_goster()
    elif k.startswith("not sil "):
        try:
            num = int(komut[8:].strip())
            not_sil(num)
        except:
            print("Doğru not numarasını gir.")
    elif k.startswith("hatırlatıcı ekle "):
        parca = komut[16:].strip()
        try:
            zaman_mesaj = parca.split(" ", 1)
            if len(zaman_mesaj) < 2:
                print("Doğru format: hatırlatıcı ekle YYYY-AA-GG SS:DD mesaj")
                return
            zaman_str, mesaj = zaman_mesaj
            hatirlatici_ekle(zaman_str, mesaj)
        except Exception:
            print("Hatalı komut formatı.")
    elif k.startswith("dosya listele "):
        klasor = komut[13:].strip()
        dosya_listele(klasor)
    elif k.startswith("dosya oluştur "):
        dosya_adi = komut[13:].strip()
        dosya_olustur(dosya_adi)
    elif k.startswith("dosya sil "):
        dosya_adi = komut[9:].strip()
        dosya_sil(dosya_adi)
    elif k == "temizle":
        os.system("cls" if os.name == "nt" else "clear")
    elif k == "çık":
        print("Görüşürüz!")
        sys.exit()
    else:
        print("Bilinmeyen komut. Yardım için 'yardım' yazabilirsin.")

# Hatırlatıcıları arka planda kontrol eden thread başlat
def hatirlatici_thread_baslat():
    t = threading.Thread(target=hatirlatici_kontrol, daemon=True)
    t.start()

# Program başlangıcı
def main():
    print(f"Merhaba {kullanici_adi}, Ege.exe kişisel asistana hoş geldin!")
    hatirlatici_thread_baslat()
    while True:
        try:
            komut = input(">>> ")
            ege_yanitla(komut)
        except Exception:
            hata_ekrani()

if __name__ == "__main__":
    main()
