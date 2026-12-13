# Bu fonksiyon girilen metindeki her karakterin onluk ve 8-bit ikilik ASCII karsiligini tablo halinde gosterir.
def ascii_tablosunu_goster(metin):
    print("\nKarakter   | Onluk (Dec) | Ikilik (Bin)")
    print("-" * 42)

    for karakter in metin:
        deger = ord(karakter)

        if deger <= 127:
            ikilik_deger = format(deger, "08b")
            print(f"'{karakter}'        | {deger:<11} | {ikilik_deger}") 
        else:
            print(f"'{karakter}'        | {deger:<11} | ASCII disi karakter")


# Bu fonksiyon verilen metni alfabedeki harfleri anahtar kadar kaydirarak Sezar yontemiyle sifreler.
def sezar_sifrele(metin, anahtar):
    sonuc = ""

    for karakter in metin:
        if "A" <= karakter <= "Z":
            baslangic = ord("A")
            harf_sirasi = ord(karakter) - baslangic
            yeni_sira = (harf_sirasi + anahtar) % 26
            sonuc += chr(baslangic + yeni_sira)

        elif "a" <= karakter <= "z":
            baslangic = ord("a")
            harf_sirasi = ord(karakter) - baslangic
            yeni_sira = (harf_sirasi + anahtar) % 26
            sonuc += chr(baslangic + yeni_sira)

        else:
            # Bosluk, rakam ve noktalama isaretleri degistirilmeden aynen korunur.
            sonuc += karakter

    return sonuc


# Bu fonksiyon sifreli metni anahtarin tersi yonunde kaydirarak orijinal metne geri cevirir.
def sezar_coz(sifreli_metin, anahtar):
    return sezar_sifrele(sifreli_metin, -anahtar)


# Bu fonksiyon kullanicidan gecerli bir tam sayi anahtar degeri alir.
def anahtar_oku():
    while True:
        try:
            anahtar = int(input("Sayisal anahtari girin: "))
            return anahtar
        except ValueError:
            print("Hatali giris! Lutfen tam sayi girin.")


# Bu fonksiyon ana menuyu ekrana getirir ve kullanici secimine gore ilgili islemi baslatir.
def main():
    while True:
        print("\n--- ASCII Donusturucu ve Sezar Sifreleme ---")
        print("1 - Metnin ASCII degerlerini goster")
        print("2 - Metni sifrele")
        print("3 - Sifreli metni coz")
        print("0 - Cikis")

        secim = input("Seciminiz: ").strip()

        if secim == "1":
            metin = input("Bir metin girin: ")
            ascii_tablosunu_goster(metin)

        elif secim == "2":
            metin = input("Sifrelenecek metni girin: ")
            anahtar = anahtar_oku()
            sifreli_metin = sezar_sifrele(metin, anahtar)
            print("Sifreli metin:", sifreli_metin)

        elif secim == "3":
            metin = input("Cozulecek metni girin: ")
            anahtar = anahtar_oku()
            orijinal_metin = sezar_coz(metin, anahtar)
            print("Cozulmus metin:", orijinal_metin)

        elif secim == "0":
            print("Program kapatildi.")
            break

        else:
            print("Gecersiz secim! Lutfen 0, 1, 2 veya 3 girin.")


if __name__ == "__main__":       #Bu Python dosyasi dogrundan calistirildiginda main() fonksiyonunu baslatir, dosya baska bir koda import edilirse calismasini onler.
    main()
