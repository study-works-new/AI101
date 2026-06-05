def hesap_makinesi():
    print("=== Hesap Makinesi ===")
    print("İşlemler: + - * /")

    sayi1 = float(input("Birinci sayıyı gir: "))
    islem = input("İşlemi gir (+, -, *, /): ")
    sayi2 = float(input("İkinci sayıyı gir: "))

    if islem == "+":
        sonuc = sayi1 + sayi2
    elif islem == "-":
        sonuc = sayi1 - sayi2
    elif islem == "*":
        sonuc = sayi1 * sayi2
    elif islem == "/":
        if sayi2 == 0:
            print("Hata: Sıfıra bölünemez!")
            return
        sonuc = sayi1 / sayi2
    else:
        print("Hata: Geçersiz işlem!")
        return

    print(f"Sonuç: {sayi1} {islem} {sayi2} = {sonuc}")

hesap_makinesi()