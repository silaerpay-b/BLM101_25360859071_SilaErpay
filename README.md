# Görsel Veri Temsili ve Piksel Sanatı (RGB & Bitmap)

## 1. Öğrenci Bilgileri

- Ad Soyad: Sıla Erpay
- Öğrenci Numarası: 25360859071

## 2. Proje Konusu: Görsel veri Temsili ve Piksel Sanatı (RGB & Bitmap)

Bu projede Python kullanılarak PPM (Portable Pixmap) formatında satranç, çizgili ve gradyan desenleri oluşturulmaktadır. Kullanıcı görüntünün boyutlarını ve iki RGB rengini belirler. Program her pikselin rengini hesaplayarak dosyaya yazar ve OpenCV ile görüntüyü ekranda gösterir.

## 3. Kurulum ve Çalıştırma

Geliştirme ortamı: Python 3.14.7 ve OpenCV. OpenCV'nin kullanılan Python sürümüyle uyumlu olması gerekir.

Terminalde OpenCV kütüphanesini yükleyiniz:

```bash
python -m pip install opencv-python
```

Ana proje klasöründe terminali açarak şu komutu çalıştırınız:

```bash
python src/kodlar.py
```

Menüden desen seçilir (1: Satranç, 2: Çizgili, 3: Gradyan). Genişlik, yükseklik ve iki RGB rengi girilir. RGB değerleri boşlukla ayrılır (örneğin `255 0 0`). Satranç için kare boyutu, çizgili desen için çizgi boyutu ve yönü de girilir. Oluşan görüntü penceresi bir tuşa basıldığında kapanır.

## 4. Proje ve Algoritma Açıklaması

### Programın mimarisi

Program önce kullanıcıdan gerekli bilgileri alır ve geçerliliklerini kontrol eder. Ardından seçilen desene ait fonksiyonu çağırır. Desen fonksiyonları PPM dosyasını oluşturur; `goruntule()` fonksiyonu ise dosyayı ekranda gösterir.

### PPM dosya yapısı

Program metin tabanlı P3 biçimini kullanır. Dosyanın başında `P3`, genişlik ve yükseklik, ardından maksimum renk değeri olan `255` bulunur. İç içe `for` döngüleri ile pikseller yukarıdan aşağıya ve soldan sağa dolaşılır. Her piksel için üç RGB değeri yazılır.

### Satranç deseni — `satranc()`

```python
(x // kare_boyutu + y // kare_boyutu) % 2
```

Tam sayı bölmesi ile pikselin bulunduğu karenin yatay ve dikey konumu hesaplanır. Bu iki değerin toplamının 2 ile bölümünden kalan sıfırsa birinci renk, değilse ikinci renk kullanılır. Böylece renkler hem yatay hem dikey yönde dönüşümlü olarak yerleşir. Sonuç `satranc.ppm` dosyasına yazılır.

### Çizgili desen — `cizgili()`

Yatay çizgiler için `y // cizgi_boyutu % 2`, dikey çizgiler için `x // cizgi_boyutu % 2` işlemi kullanılır. Kalan sıfır olduğunda birinci renk, diğer durumda ikinci renk yazılır. Yön seçimi 1 ise yatay, 2 ise dikey çizgiler oluşturulur. Sonuç `cizgili.ppm` dosyasına yazılır.

### Gradyan desen — `gradyan()`

RGB değerleri `map(int, ...)` ile tam sayıya dönüştürülür. Pikselin yatay konumuna göre `oran = x / (genislik - 1)` hesaplanır. Her renk kanalı için aşağıdaki doğrusal geçiş işlemi uygulanır:

```python
yeni_deger = int(baslangic + (bitis - baslangic) * oran)
```

Böylece soldan sağa birinci renkten ikinci renge kademeli geçiş sağlanır. Genişlik 1 olduğunda sıfıra bölme hatasını önlemek için oran 0 alınır. Sonuç `gradyan.ppm` dosyasına yazılır.

### Görüntüleme — `goruntule()`

`cv2.imread()` ile dosya okunur. Okuma başarılıysa `cv2.imshow()` ile görüntülenir. `cv2.waitKey(0)` bir tuşa basılmasını bekler ve `cv2.destroyAllWindows()` pencereleri kapatır. Dosya okunamazsa hata mesajı gösterilir.

### Girdi kontrolleri

Desen seçiminin 1–3, çizgi yönünün 1–2 arasında olması kontrol edilir. Görüntü boyutları, kare boyutu ve çizgi boyutu pozitif olmalıdır. Her RGB girişi üç adet 0–255 aralığında ASCII ondalık tam sayı içermelidir. Geçersiz değerlerde kullanıcıdan yeniden giriş istenir. Sayısal seçim ve boyut alanlarına tam sayı olmayan girişler yapılırsa mevcut kod `ValueError` verebilir.

### Örnek kullanım

| Girdi | Örnek değer |
| --- | --- |
| Desen | 1 (Satranç) |
| Genişlik | 400 |
| Yükseklik | 400 |
| Birinci renk | 0 0 0 |
| İkinci renk | 255 255 255 |
| Kare boyutu | 50 |

Bu girişlerle 400 × 400 piksel boyutunda, 50 piksellik karelerden oluşan siyah-beyaz bir satranç deseni üretilir.
