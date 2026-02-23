import math          # Import library matematika (sqrt, sin, cos, log, dll)
import re            # Import regex untuk memecah string jadi token

def jumlahin(a, b):  # Fungsi penjumlahan
    return a + b     # Mengembalikan hasil a + b

def kurangin(a, b):  # Fungsi pengurangan
    return a - b     # Mengembalikan hasil a - b

def kaliin(a, b):    # Fungsi perkalian
    return a * b     # Mengembalikan hasil a * b

def bagiin(a, b):    # Fungsi pembagian
    if b == 0:       # Cek apakah pembagi nol
        raise ValueError("Error: Gak bisa bagi sama nol!")  # Jika nol → error
    return a / b     # Mengembalikan hasil pembagian

def pangkat_angka(a, b):  # Fungsi perpangkatan
    return a ** b         # a pangkat b

def sisa_bagi(a, b):      # Fungsi modulo (sisa bagi)
    if b == 0:            # Cek pembagi nol
        raise ValueError("Error: Modulo nol itu gak bisa!")  # Jika nol → error
    return a % b          # Mengembalikan sisa bagi

def hitung_akar(a):       # Fungsi akar kuadrat
    if a < 0:             # Cek angka negatif
        raise ValueError("Error: Angka negatif gak ada akarnya!")  # Error jika negatif
    return math.sqrt(a)   # Hitung akar menggunakan math.sqrt()

def pecah_input(teks):    # Fungsi memecah ekspresi jadi token
    return re.findall(r'\d+\.?\d*|[+\-*/%^()]|[a-zA-Z]+', teks.replace(" ", ""))  
    # Regex ambil angka, operator, dan huruf lalu hapus spasi

def eksekusi_hitung(list_data, posisi, fungsi_operator):  # Eksekusi operasi pada list
    n1 = float(list_data[posisi - 1])  # Ambil angka kiri operator
    n2 = float(list_data[posisi + 1])  # Ambil angka kanan operator
    hasil = fungsi_operator(n1, n2)    # Jalankan fungsi operator
    
    list_baru = list_data[:posisi-1] + [str(hasil)] + list_data[posisi+2:]  
    # Ganti angka kiri, operator, angka kanan dengan hasil
    
    return list_baru  # Kembalikan list yang sudah diperbarui

def proses_urut_mtk(tokens):  # Mengatur urutan operasi matematika (precedence)
    data = tokens[:]          # Copy list agar tidak merusak asli
    
    while '^' in data:        # Kerjakan pangkat dulu
        idx = data.index('^') # Cari posisi operator ^
        data = eksekusi_hitung(data, idx, pangkat_angka)  # Eksekusi pangkat
    
    while any(op in data for op in ['*', '/', '%']):  # Kerjakan *, /, %
        for i, t in enumerate(data):  # Loop list
            if t in ['*', '/', '%']:  # Jika ketemu operator
                if t == '*': data = eksekusi_hitung(data, i, kaliin)
                elif t == '/': data = eksekusi_hitung(data, i, bagiin)
                elif t == '%': data = eksekusi_hitung(data, i, sisa_bagi)
                break  # Hentikan loop agar mulai ulang dari awal
    
    while any(op in data for op in ['+', '-']):  # Terakhir + dan -
        for i, t in enumerate(data):
            if t in ['+', '-']:
                if t == '+': data = eksekusi_hitung(data, i, jumlahin)
                elif t == '-': data = eksekusi_hitung(data, i, kurangin)
                break

    return float(data[0])  # Hasil akhir dikembalikan sebagai float

def mode_ilmiah():  # Mode kalkulator ilmiah
    print("\n--- MODE ILMIAH ---")
    print("1. Sin  2. Cos  3. Tan  4. Log  5. Ln")
    pilih = input("Pilih (1-5): ")  # Input pilihan user
    try:
        angka = float(input("Masukkan angka: "))  # Input angka
        
        if pilih == '1': print(f"Hasil: {math.sin(math.radians(angka))}")  # Sin (derajat)
        elif pilih == '2': print(f"Hasil: {math.cos(math.radians(angka))}")  # Cos (derajat)
        elif pilih == '3': print(f"Hasil: {math.tan(math.radians(angka))}")  # Tan (derajat)
        elif pilih == '4': print(f"Hasil: {math.log10(angka)}")  # Log basis 10
        elif pilih == '5': print(f"Hasil: {math.log(angka)}")  # Ln (natural log)
    
    except Exception as e:
        print(f"Error: {e}")  # Tangkap error

def main():  # Fungsi utama program
    while True:  # Loop terus sampai user keluar
        print("\n=== KALKULATOR ARITMATIKA ===")
        print("1. Operasi Dasar")
        print("2. Operasi Ilmiah")
        print("3. Ekspresi Berantai")
        print("4. Keluar")
        
        opsi = input("Pilih: ")  # Input pilihan
        
        if opsi == '1':  # Mode operasi dasar
            try:
                a = float(input("Angka 1: "))
                op = input("Operator (+, -, *, /, ^, %, √): ")
                
                if op == '√':  # Jika akar
                    print(f"Hasil: {hitung_akar(a)}")
                    continue
                
                b = float(input("Angka 2: "))
                
                if op == '+': print(f"Hasil: {jumlahin(a, b)}")
                elif op == '-': print(f"Hasil: {kurangin(a, b)}")
                elif op == '*': print(f"Hasil: {kaliin(a, b)}")
                elif op == '/': print(f"Hasil: {bagiin(a, b)}")
                elif op == '^': print(f"Hasil: {pangkat_angka(a, b)}")
                elif op == '%': print(f"Hasil: {sisa_bagi(a, b)}")
            
            except Exception as e:
                print(f"Error: {e}")
        
        elif opsi == '2':
            mode_ilmiah()  # Panggil mode ilmiah
            
        elif opsi == '3':
            soal = input("Masukkan ekspresi: ")
            try:
                tokens = pecah_input(soal)  # Pecah jadi token
                hasil_akhir = proses_urut_mtk(tokens)  # Proses hitung
                print(f"Hasil: {hasil_akhir}")
                print(f"Langkah: {soal} = {hasil_akhir}")
            except Exception as e:
                print(f"Terjadi kesalahan: {e}")
        
        elif opsi == '4':
            print("Program dimatikan. Bye!")
            break  # Keluar dari loop

if __name__ == "__main__":  # Jika file dijalankan langsung
    main()  # Jalankan program