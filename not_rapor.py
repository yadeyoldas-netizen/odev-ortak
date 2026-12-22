from not_analiz import notlar, ortalama, en_yuksek, en_dusuk, gecen, kalan

print("\n--- NOT ANALİZ RAPORU ---")

if len(notlar) > 0:
    print("Girilen notlar:", notlar)
    print("Öğrenci sayısı:", len(notlar))
    print("Ortalama:", ortalama)
    print("En yüksek not:", en_yuksek)
    print("En düşük not:", en_dusuk)
    print("Geçen öğrenci sayısı:", gecen)
    print("Kalan öğrenci sayısı:", kalan)

    if ortalama >= 50:
        print("Genel durum: Başarılı")
    else:
        print("Genel durum: Tekrar çalışma gerekli")

else:
    print("Hiç not girilmedi.")
