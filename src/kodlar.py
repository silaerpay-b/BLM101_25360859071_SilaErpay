import cv2

# Kullanıcıya desen seçeneklerini gösterir.
print("------ PPM DESEN OLUŞTURUCU ------")
print("1- Satranç Desen")
print("2- Çizgili Desen")
print("3- Gradyan Desen")

secim = int(input("Desen seçiniz: "))  # Kullanıcının oluşturmak istediği desen seçilir.

while secim not in [1, 2, 3]:
    print("Geçersiz seçim! Tekrar deneyiniz.")
    secim = int(input("Desen seçiniz: "))

# Görselin piksel cinsinden boyutları alınır.
genislik = int(input("Genislik: "))
yukseklik = int(input("Yükseklik: "))

while genislik <= 0 or yukseklik <= 0:
    print("Görsel boyutları pozitif olmalıdır!")
    genislik = int(input("Genislik: "))
    yukseklik = int(input("Yükseklik: "))

# RGB değerleri split() ile ayrı elemanlara bölünerek listede tutulur.
renk1 = input("Birinci renk (RGB): ").split()
renk2 = input("İkinci renk (RGB): ").split()

while len(renk1) != 3 or len(renk2) != 3 or not all(
    r.isascii() and r.isdecimal() and int(r) in range(256)
    for r in renk1 + renk2
):
    print("Geçerli bir RGB değeri giriniz!")
    renk1 = input("Birinci renk (RGB): ").split()
    renk2 = input("İkinci renk (RGB): ").split()

# İki farklı renk kullanarak satranç tahtası deseni oluşturur.
def satranc(genislik, yukseklik, kare_boyutu, renk1, renk2):

    with open("satranc.ppm", "w") as file:

        # PPM dosyasının başlık bilgileri yazılır.
        file.write("P3\n")
        file.write(f"{genislik} {yukseklik}\n")
        file.write("255\n")

        # Görseldeki bütün pikseller satır ve sütün olarak dolaşılır.
        for y in range(yukseklik):
            for x in range(genislik):

                # Pikselin bulunduğu karenin konumuna göre renk belirlenir.
                if(x // kare_boyutu + y // kare_boyutu) % 2 == 0:
                    file.write(" ".join(renk1) + "\n")
                else:
                    file.write(" ".join(renk2) + "\n")


def cizgili(genislik, yukseklik, cizgi_boyutu, renk1, renk2, yon):

    with open("cizgili.ppm", "w") as file:

        # PPM dosyasının başlık bilgileri yazılır.
        file.write("P3\n")
        file.write(f"{genislik} {yukseklik}\n")
        file.write("255\n")

        # Görseldeki bütün pikseller dolaşılır.
        for y in range(yukseklik):
            for x in range(genislik):

                # Yatay çizgilerde renk, satır konumuna göre belirlenir.
                if yon == 1:
                    if(y // cizgi_boyutu % 2 == 0):
                        file.write(" ".join(renk1) + "\n")
                    else:
                        file.write(" ".join(renk2) + "\n")

                # Dikey çizgilerde renk, sütun konumuna göre belirlenir.
                elif yon == 2:
                    if(x // cizgi_boyutu % 2 == 0):
                        file.write(" ".join(renk1) + "\n")
                    else:
                        file.write(" ".join(renk2) + "\n")


# İki RGB rengi arasında soldan sağa kademeli renk geçişi oluşturur.
def gradyan(genislik, yukseklik, renk1, renk2):

    # Matematiksel işlem yapabilmek için RGB değerleri tam sayıya dönüştürülür.
    renk1 = list(map(int, renk1))
    renk2 = list(map(int, renk2))

    with open("gradyan.ppm", "w") as file:
        file.write("P3\n")
        file.write(f"{genislik} {yukseklik}\n")
        file.write("255\n")

        for y in range(yukseklik):
            for x in range(genislik):

                # Genişlik 1 olduğunda sıfıra bölme hatası önlenir.
                if genislik == 1:
                    oran = 0
                else:
                    oran = x / (genislik - 1)    # Pikselin yatay konumuna göre 0 ile 1 arasında oran hesaplanır.

                # Her renk kanalının geçiş değeri ayrı ayrı hesaplanır.
                r = int(renk1[0] + (renk2[0] - renk1[0]) * oran)
                g = int(renk1[1] + (renk2[1] - renk1[1]) * oran)
                b = int(renk1[2] + (renk2[2] - renk1[2]) * oran)

                file.write(f"{r} {g} {b}\n")    # Hesaplanan RGB değerleri dosyaya yazılır.


# Oluşturulan PPM dosyasını OpenCV ile görüntüler.
def goruntule(dosya_adi):

    # Görsel dosyası okunur.
    resim = cv2.imread(dosya_adi)

    # Dosyanın doğru okunup okunmadığı kontrol edilir.
    if resim is None:
        print("Dosya okunamadı!")
    else:
        cv2.imshow("PPM Deseni", resim)
        cv2.waitKey(0)   # Kullanıcı bir tuşa basana kadar görsel açık tutulur.
        cv2.destroyAllWindows() # Açılan görüntü pencereleri kapatılır.

# Kullanıcının seçimine göre ilgili desen fonksiyonu çalıştırılır.
if secim == 1:

    kare_boyutu = int(input("Kare boyutu: "))  # Satranç desenindeki karelerin piksel cinsinden boyutu alınır.

    while kare_boyutu <= 0:
        print("Geçersiz kare boyutu!")
        kare_boyutu = int(input("Kare boyutu: "))

    satranc(genislik, yukseklik, kare_boyutu, renk1, renk2)
    goruntule("satranc.ppm")

elif secim == 2:

    cizgi_boyutu = int(input("Cizgi boyutu: ")) # Çizgilerin piksel cinsinden kalınlığı alınır.

    while cizgi_boyutu <= 0:
        print("Çizgi boyutu pozitif olmalıdır!")
        cizgi_boyutu = int(input("Cizgi boyutu: "))

    # Kullanıcıdan çizgiilerin yönü alınır.
    print("1- Yatay cizgi")
    print("2- Dikey cizgi")
    yon = int(input("Çizgi yönünü seçiniz: "))

    while yon not in [1, 2]:
        print("Geçersiz çizgi yönü!")
        yon = int(input("Çizgi yönünü seçiniz: "))
        
    cizgili(genislik, yukseklik, cizgi_boyutu, renk1, renk2, yon)
    goruntule("cizgili.ppm")

elif secim == 3:

    gradyan(genislik, yukseklik, renk1, renk2)
    goruntule("gradyan.ppm")

else:
    print("Gecersiz secim!")