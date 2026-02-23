def get_classification(celsius): # fungsi untuk klasifikasi suhu berdasarkan celcius 
    """Fungsi untuk menentukan klasifikasi suhu berdasarkan Celcius"""
    
    # cek suhu dari yang paling rendah dulu
    if celsius <= 0:
        return "Beku"
    elif 1 <= celsius <= 15:
        return "Dingin"
    elif 16 <= celsius <= 25:
        return "Normal"
    elif 26 <= celsius <= 35:
        return "Panas"
    else:  # kalau lebih dari 35
        return "Sangat Panas"


def to_celsius(value, unit): # fungsi mengubah semua satuan ke celsius 
    """Mengubah semua satuan ke Celsius terlebih dahulu"""
    
    # supaya perhitungannya mudah, semua diubah ke Celsius dulu
    if unit == 'C':
        return value  # kalau sudah Celsius tidak perlu diubah
    elif unit == 'F':
        return (value - 32) * 5/9  # rumus Fahrenheit ke Celsius
    elif unit == 'K':
        return value - 273.15  # rumus Kelvin ke Celsius
    elif unit == 'R':
        return value * 5/4  # rumus Reamur ke Celsius
    return value


def from_celsius(celsius, unit): # fungsi mengubah dari celsius ke satuan tujuan 
    """Mengubah dari Celsius ke satuan tujuan"""
    
    # setelah dihitung dalam Celsius, baru diubah ke satuan tujuan
    if unit == 'C':
        return celsius
    elif unit == 'F':
        return (celsius * 9/5) + 32
    elif unit == 'K':
        return celsius + 273.15
    elif unit == 'R':
        return celsius * 4/5
    return celsius


def menu_konversi(): #fungsi untuk menu konvesi suhu
    print("\n--- 1. Konversi Satuan ---")
    
    # input satuan asal dan tujuan
    from_unit = input("Dari (C/F/K/R): ").upper()
    to_unit = input("Ke (C/F/K/R): ").upper()
    
    try:
        value = float(input("Nilai: "))
        
        # langkah pertama ubah ke Celsius
        celsius_val = to_celsius(value, from_unit)
        
        # lalu ubah ke satuan yang diinginkan
        result = from_celsius(celsius_val, to_unit)
        
        # klasifikasi dihitung berdasarkan Celsius
        classification = get_classification(celsius_val)
        
        print(f"Hasil: {result:.1f}°{to_unit}")
        print(f"Klasifikasi (dasar °C): {classification}")
        
    except ValueError:
        # kalau user tidak input angka
        print("Error: Masukkan angka yang valid!")


def menu_tabel(): # buat nampilin tabel konversi dari 0°C sampai 100°C
    print("\n--- 2. Tabel Konversi (0°C - 100°C) ---")
    
    # format supaya tabel rapi
    print(f"{'C':<10} {'F':<10} {'K':<10} {'R':<10}") 
    print("-" * 40)
    
    # perulangan dari 0 sampai 100 dengan jarak 10
    for c in range(0, 101, 10):
        f = from_celsius(c, 'F')
        k = from_celsius(c, 'K')
        r = from_celsius(c, 'R')
        
        print(f"{c:<10} {f:<10.1f} {k:<10.2f} {r:<10.1f}")


def menu_klasifikasi(): # buat klasifikasi suhu berdasarkan input celsius saja
    print("\n--- 3. Klasifikasi Suhu (Khusus Celsius) ---")
    
    try:
        # hanya menerima input dalam Celsius
        val = float(input("Masukkan Suhu (°C): "))
        status = get_classification(val)
        
        print(f"Suhu {val}°C termasuk kategori: {status}")
    except ValueError:
        print("Error: Masukkan angka yang valid!")


def main():
    # perulangan utama supaya program tidak langsung berhenti
    while True:
        print("\n=== KALKULATOR SUHU ===")
        print("1. Konversi Satuan")
        print("2. Tabel Konversi")
        print("3. Klasifikasi Suhu")
        print("4. Keluar")
        
        pilihan = input("Pilih: ")
        
        if pilihan == '1':
            menu_konversi()
        elif pilihan == '2':
            menu_tabel()
        elif pilihan == '3':
            menu_klasifikasi()
        elif pilihan == '4':
            print("Program selesai. Terima kasih!")
            break  # keluar dari while
        else:
            print("Pilihan tidak valid. Silakan pilih 1-4.")


# supaya fungsi main dijalankan saat file dieksekusi
if __name__ == "__main__":
    main()