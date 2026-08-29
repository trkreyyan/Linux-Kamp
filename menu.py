gorevler = []

while True:
    print("\n--- GÖREV YÖNETİCİSİ ---")
    print("1 - Görev Ekle")
    print("2 - Görevleri Listele")
    print("3 - Görev Sil")
    print("4 - Çıkış")
    
    secim = input("İşlem seçin (1-4): ")

    if secim == "1":
        yeni_gorev = input("Eklenecek görevi yazın: ")
        gorevler.append(yeni_gorev)
        print("✅ Görev başarıyla eklendi.")
    elif secim == "2":
        if len(gorevler) == 0:
            print("Liste şu an boş.")
        else:
            print("\nGörev Listeniz:")
            toplam_gorv_sayısı=0;
            for sira, gorev in enumerate(gorevler, 1):
                toplam_gorev_sayısı=1+toplam_gorev_sayısı
                print(f"{sira}. {gorev}")
            print("Toplam görev sayınız:"+toplam_gorev_sayısı)
    elif secim == "3":
        if len(gorevler) == 0:
            print("Silinecek görev yok.")
        else:
            silinecek_no = int(input("Silmek istediğiniz görev no: "))
            if 1 <= silinecek_no <= len(gorevler):
                silinen = gorevler.pop(silinecek_no - 1)
                print(f"🗑️ '{silinen}' görevi silindi.")
            else:
                print("Geçersiz görev numarası!")
    elif secim == "4":
        print("Programdan çıkılıyor...")
        break
    else:
        print("Geçersiz seçim, tekrar deneyin.")
