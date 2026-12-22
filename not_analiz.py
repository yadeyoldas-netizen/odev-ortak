from not_alma import notlar

toplam = 0
gecen = 0
kalan = 0

if len(notlar) > 0:
    en_yuksek = notlar[0]
    en_dusuk = notlar[0]

    for notu in notlar:
        toplam += notu

        if notu > en_yuksek:
            en_yuksek = notu

        if notu < en_dusuk:
            en_dusuk = notu

        if notu >= 50:
            gecen += 1
        else:
            kalan += 1

    ortalama = toplam / len(notlar)

else:
    ortalama = 0
    en_yuksek = 0
    en_dusuk = 0
