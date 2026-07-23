#alısveriş sepeti uygulaması
import csv
import os

filename="7.0/alisveris.csv"

#kullanıcıdan veri almak
def veri_al():
    urun_adi = input("Ürün adı:")
    urun_fiyati = float(input("Ürün fiyati:"))
    urun_miktari = int(input("Ürün miktarı:"))
    return {"urun_adi": urun_adi, "urun_fiyati": urun_fiyati, "urun_miktari": urun_miktari}

#CSV ye yazma fonk
def csv_yaz(veriler):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, mode='a', newline="", encoding="utf-8") as file:
        fieldnames = ["urun_adi", "urun_fiyati", "urun_miktari"]

        csv_writer = csv.DictWriter(file, fieldnames=fieldnames)

        # Eğer dosya yeni ise başlık ekle
        if file.tell() == 0:
            csv_writer.writeheader()
        csv_writer.writerow(veriler)


kullanici_verileri = veri_al()
csv_yaz(kullanici_verileri)
print(f"{kullanici_verileri['urun_adi']} başarıyla eklendi")


#adım 2: CSV dosyanın okuma ve alışveriş sepeti özeti hesaplama
def csv_okuma():
    toplam_harcama = 0
    with open(filename, mode='r', newline="", encoding="utf-8") as file:
        csv_reader = csv.DictReader(file)

        # Verileri oku ve özet hesapla
        for row in csv_reader:
            urun_adi = row["urun_adi"]
            urun_fiyati = float(row["urun_fiyati"])
            urun_miktari = int(row["urun_miktari"])

            #Toplam harcamayı hesapla
            toplam_harcama += urun_fiyati * urun_miktari
            
            # alışverişi yazdır
            print(f"\n{urun_adi}-{urun_miktari} adet, {urun_fiyati:.2f} TL")
        print(f"Toplam harcama: {toplam_harcama:.2f} TL")

csv_okuma()


#csv dosyasındaki verileri güncelleme veya silme
def csv_guncelle():
    urun_adi = input("\nGüncelenen ürün adı: ")
    yeni_fiyat = input("Yeni fiyat: ")
    yeni_miktari = input("Yeni miktar: ")

    yeni_deger = []
    guncellendimi = False
    
    with open(filename, mode='r', newline="", encoding="utf-8") as file:
        fieldnames = ["urun_adi", "urun_fiyati", "urun_miktari"]
        csv_reader = csv.DictReader(file)
        
        for row in csv_reader:
            if row["urun_adi"].lower() == urun_adi.lower():
                row["urun_fiyati"] = float(yeni_fiyat)
                row["urun_miktari"] = int(yeni_miktari)
                guncellendimi = True
            yeni_deger.append(row)
    
    if guncellendimi:
        with open(filename, mode='w', newline="", encoding="utf-8") as file:
            csv_writer = csv.DictWriter(file, fieldnames=fieldnames)
            csv_writer.writeheader()
            csv_writer.writerows(yeni_deger)
        print(f"✓ {urun_adi} başarıyla güncellendi!")
    else:
        print(f"✗ {urun_adi} bulunamadı!")


# Ürün silme fonksiyonu
def csv_sil():
    urun_adi = input("\nSilinecek ürün adı: ")
    yeni_deger = []
    silinendimi = False
    
    with open(filename, mode='r', newline="", encoding="utf-8") as file:
        fieldnames = ["urun_adi", "urun_fiyati", "urun_miktari"]
        csv_reader = csv.DictReader(file)
        
        for row in csv_reader:
            if row["urun_adi"].lower() != urun_adi.lower():
                yeni_deger.append(row)
            else:
                silinendimi = True
    
    if silinendimi:
        with open(filename, mode='w', newline="", encoding="utf-8") as file:
            csv_writer = csv.DictWriter(file, fieldnames=fieldnames)
            csv_writer.writeheader()
            csv_writer.writerows(yeni_deger)
        print(f"✓ {urun_adi} başarıyla silindi!")
    else:
        print(f"✗ {urun_adi} bulunamadı!")


# Ana menü
def menu():
    while True:
        print("\n" + "="*40)
        print("ALIŞVERIŞ SEPETİ UYGULAMASI")
        print("="*40)
        print("1. Ürün Ekle")
        print("2. Alışveriş Özeti Göster")
        print("3. Ürün Güncelle")
        print("4. Ürün Sil")
        print("5. Çıkış")
        print("="*40)
        
        secim = input("Seçim yapınız (1-5): ")
        
        if secim == "1":
            kullanici_verileri = veri_al()
            csv_yaz(kullanici_verileri)
        elif secim == "2":
            csv_okuma()
        elif secim == "3":
            csv_guncelle()
        elif secim == "4":
            csv_sil()
        elif secim == "5":
            print("Program sonlandırılıyor... Hoşça kalın!")
            break
        else:
            print("✗ Geçersiz seçim! Lütfen 1-5 arasında bir sayı girin.")


# Programı Çalıştır
if __name__ == "__main__":
    menu()
