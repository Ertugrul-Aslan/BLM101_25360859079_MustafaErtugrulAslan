# Karakter Temsili ve Metin Gizleme (ASCII & Sezar Şifreleme)

**Ders:** BLM101 Bilgisayar Mühendisliğine Giriş  
**Bölüm:** Bursa Teknik Üniversitesi — Bilgisayar Mühendisliği  
**Hazırlayan:** Mustafa Ertuğrul Aslan — 25360859079

---

## 1. Kod Ne Yapar?
Bu proje, metin tabanlı verilerin bilgisayar belleğinde sayısal ve ikilik (binary) olarak nasıl temsil edildiğini incelemek ve temel kriptografik gizleme yöntemlerinden **Sezar (Caesar) şifreleme** algoritmasını uygulamak için geliştirilmiş menü tabanlı bir Python konsol uygulamasıdır.

Program kullanıcıya 3 temel işlev sunar:
1. **ASCII Tablosu Oluşturma:** Girilen metindeki her karakterin standart ASCII (`0–127`) aralığındaki onluk (decimal) ve 8-bit ikilik (binary) karşılıklarını tablo halinde gösterir.
2. **Sezar Şifreleme:** Girilen açık metindeki (plaintext) büyük ve küçük İngiliz alfabesi harflerini kullanıcının belirlediği anahtar değeri kadar ileri kaydırarak şifreli metin (ciphertext) üretir.
3. **Sezar Şifre Çözme:** Şifrelenmiş metni aynı anahtar değeriyle geriye doğru kaydırarak orijinal haline döndürür.

---

## 2. Proje Yapısı ve Nasıl Çalıştırılır?

### Klasör Yapısı
```text
├── src/
│   └── bmgproje.py    # Uygulamanın ana Python kaynak kodu
├── sunum.pdf          # Proje sunum dosyası
└── README.md          # Proje dokümantasyonu
```

### Gereksinimler ve Çalıştırma Adımları
* Sistemde **Python 3.x** kurulu olması yeterlidir; herhangi bir harici kütüphane kurulumu gerekmez.
* Terminali (veya komut istemcisini) projenin ana dizininde açıp aşağıdaki komutu çalıştırın:

```bash
python src/bmgproje.py
```

* Program açıldığında ekrandaki menüden `1`, `2`, `3` seçenekleriyle ilgili işlemi başlatabilir, `0` tuşu ile uygulamadan çıkış yapabilirsiniz.

---

## 3. Algoritmik Mantık

### A. Karakterlerin Sayısal ve 8-Bit İkilik (Binary) Dönüşümü
Bilgisayar sistemleri karakterleri doğrudan değil, her karaktere atanan sayısal kodlar üzerinden saklar:
1. Girilen metin üzerinde karakter bazlı döngü (`for karakter in metin`) kurulur.
2. Python'un yerleşik `ord(karakter)` fonksiyonu ile karakterin onluk (decimal) ASCII kodu elde edilir.
3. Karakterin standart 7-bit ASCII sınırında (`0 <= deger <= 127`) olup olmadığı kontrol edilir; bu aralığın dışındaki karakterler uyarı ile belirtilir.
4. `format(deger, "08b")` fonksiyonu kullanılarak onluk sayı, başına eksik basamakları tamamlayacak şekilde sıfır eklenmiş **8 haneli ikilik (binary)** biçime dönüştürülür (Örn: `'A'` → `65` → `01000001`).

### B. Sezar Şifreleme ve Modüler Aritmetik (`% 26`)
Sezar algoritması yerine koyma (*substitution*) esasına dayanır ve harfleri alfabe üzerinde dairesel olarak kaydırır:
1. **Alfabe İndeksleme:** Harfin ASCII değerinden alfabenin başlangıç kodu (`'A'` için `65`, `'a'` için `97`) çıkarılarak harfin `0–25` aralığındaki sıra numarası bulunur.
2. **Dairesel Kaydırma:** `'Z'` veya `'z'` harfinden sonra alfabe sonunun taşmasını önlemek için modüler aritmetik uygulanır:

```text
yeni_indeks = (mevcut_indeks + anahtar) % 26
```

3. **Karaktere Dönüştürme:** Hesaplanan yeni indeks, başlangıç ASCII değerine eklenir ve `chr()` fonksiyonu ile tekrar karaktere çevrilir.
4. **Harf Dışı Karakterlerin Korunması:** Boşluk, rakam ve noktalama işaretleri kaydırma işlemine sokulmadan doğrudan sonuç metnine eklenir.
5. **Şifre Çözme:** Çözme işlemi algoritmik olarak şifrelemenin tersidir; `sezar_coz()` fonksiyonu aynı mantığı `-anahtar` değeri ile çalıştırarak metni geri çözer.

### C. Fonksiyonel Modülerlik ve Hata Yönetimi
* `ascii_tablosunu_goster(metin)`: ASCII ve binary dönüşüm çıktısını biçimlendirir.
* `sezar_sifrele(metin, anahtar)` & `sezar_coz(metin, anahtar)`: Şifreleme ve çözme işlemlerini yürütür.
* `anahtar_oku()`: `try-except ValueError` bloğu kullanarak kullanıcının anahtar yerine harf veya geçersiz veri girmesi durumunda programın çökmesini engeller.
* `main()`: Ana menü döngüsünü (`while True`) ve kullanıcı seçimlerini yönetir.

---

## 4. Örnek Çalışma

Anahtar `3` ile şifreleme:

```text
Girdi  : Hello, World!
Çıktı  : Khoor, Zruog!
```

---

## 5. Sınırlamalar
* Yalnızca İngiliz alfabesi (`A–Z`, `a–z`) kaydırılır; Türkçe karakterler (`ç, ğ, ı, ö, ş, ü`) olduğu gibi bırakılır.
* Sezar şifrelemesi yalnızca 25 farklı anahtar sunduğu için güvenli değildir; tüm olası anahtarlar kolayca denenebilir.

---

## 6. Kaynak
* Brookshear, J. G., & Brylow, D. — *Computer Science: An Overview*, Chapter 1 — 1.4 Representing Information (Text Storage, ASCII Table).
