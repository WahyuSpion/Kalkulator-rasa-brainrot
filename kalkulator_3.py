# tugas konversi basis bilangan

def dari_desimal(n, basis):  # fungsi untuk ubah desimal ke basis lain
    """Ubah angka desimal ke basis lain pakai pembagian sisa"""
    
    if n == 0:  # kalau angkanya 0 langsung return
        return "0", ["0 / {} = 0 sisa 0".format(basis)]
    
    karakter = "0123456789ABCDEF"  # daftar karakter sampai heksa
    hasil_str = ""  # untuk menyimpan hasil akhir
    list_langkah = []  # untuk menyimpan langkah perhitungan
    angka_temp = n  # simpan angka awal supaya bisa diproses
    
    while angka_temp > 0:  # looping sampai angka habis dibagi
        sisa = angka_temp % basis  # cari sisa pembagian
        hasil_str = karakter[sisa] + hasil_str  # sisa ditaruh di depan
        list_langkah.append(f"{angka_temp} / {basis} = {angka_temp // basis} sisa {sisa} ↑")  # simpan langkah
        angka_temp = angka_temp // basis  # bagi lagi
    
    return hasil_str, list_langkah  # kembalikan hasil dan langkah


def ke_desimal(angka, basis):  # fungsi ubah basis lain ke desimal
    """Ubah basis lain ke desimal pakai sistem pangkat"""
    
    karakter = "0123456789ABCDEF"  # karakter yang dipakai
    angka = str(angka).upper()  # ubah ke string dan kapital
    total = 0  # untuk menyimpan hasil akhir
    jalannya = []  # simpan proses perhitungan
    power = len(angka) - 1  # pangkat mulai dari kiri
    
    for digit in angka:  # ambil tiap digit
        nomer = karakter.index(digit)  # cari nilai digit
        itungan = nomer * (basis ** power)  # hitung pakai rumus pangkat
        total += itungan  # tambahkan ke total
        jalannya.append(f"{digit}×{basis}^{power} = {itungan}")  # simpan langkah
        power -= 1  # pangkat dikurangi
    
    return total, jalannya  # kembalikan hasil dan langkah


def proses_konversi(input_user, dari, ke):  # fungsi utama konversi
    """Konversi basis lewat desimal dulu"""
    
    if dari == 10:  # kalau sudah desimal
        desimal_hasil = int(input_user)  # langsung ubah ke int
        step1 = [f"Sudah desimal: {desimal_hasil}"]
    else:
        desimal_hasil, step1 = ke_desimal(input_user, dari)  # ubah ke desimal dulu
    
    if ke == 10:  # kalau tujuan desimal
        akhir = str(desimal_hasil)
        step2 = [f"Hasil desimal: {akhir}"]
    else:
        akhir, step2 = dari_desimal(desimal_hasil, ke)  # ubah ke basis tujuan
    
    return akhir, desimal_hasil, step1, step2  # kirim semua hasil


# bagian perhitungan tambah/kurang

def itung_basis_campur(a, b, tanda, basisnya):  # fungsi aritmatika basis
    """Tambah atau kurang angka dalam basis tertentu"""
    
    v1, _ = ke_desimal(a, basisnya)  # ubah angka pertama ke desimal
    v2, _ = ke_desimal(b, basisnya)  # ubah angka kedua ke desimal
    
    if tanda == '+':  # kalau tambah
        hasil_des = v1 + v2
    else:  # kalau kurang
        hasil_des = v1 - v2
    
    if hasil_des < 0:  # kalau hasil negatif
        teks_hasil = "-" + dari_desimal(abs(hasil_des), basisnya)[0]
    else:
        teks_hasil = dari_desimal(hasil_des, basisnya)[0]
    
    lebar = max(len(a), len(b), len(teks_hasil))  # cari lebar terpanjang
    baris1 = str(a).upper().zfill(lebar)  # rapikan angka pertama
    baris2 = str(b).upper().zfill(lebar)  # rapikan angka kedua
    hasil_tampil = str(teks_hasil).upper().zfill(lebar)  # rapikan hasil
    
    kotak = [  # buat tampilan susun ke bawah
        f"  {baris1}",
        f"{tanda} {baris2}",
        "  " + "-" * lebar,
        f"  {hasil_tampil}"
    ]
    
    return teks_hasil, kotak, v1, v2, hasil_des  # kembalikan semua hasil


# menu konversi

def menu_ubah_basis():
    print("\n--- 1. Menu Ganti Basis ---")
    print("1. Desimal, 2. Biner, 3. Oktal, 4. Heksa")
    
    try:
        p1 = int(input("Dari (1-4): "))  # pilih basis awal
        p2 = int(input("Ke (1-4): "))  # pilih basis tujuan
        isi = input("Angka: ").upper()  # input angka
        
        map_b = {1: 10, 2: 2, 3: 8, 4: 16}  # mapping basis
        nama_b = {1: "Desimal", 2: "Biner", 3: "Oktal", 4: "Heksa"}  # nama basis
        
        b_awal = map_b[p1]  # ambil nilai basis awal
        b_tujuan = map_b[p2]  # ambil nilai basis tujuan
        
        res, des, s1, s2 = proses_konversi(isi, b_awal, b_tujuan)  # proses konversi
        
        print(f"\nCara Konversi ({nama_b[p1]} ke {nama_b[p2]}):")
        
        if b_awal != 10:  # kalau bukan dari desimal
            print("\nStep 1: Ke Desimal")
            for x in s1:
                print(x)
            print(f"Total = {des}")
        
        if b_tujuan != 10:  # kalau bukan ke desimal
            print(f"\nStep 2: Ke {nama_b[p2]}")
            for x in reversed(s2):
                print(x)
        
        print(f"\nHasil Akhir: {res}")
            
    except:
        print("Input tidak valid!")


# menu aritmatika

def menu_itungan(): 
    print("\n--- 2. Menu Tambah/Kurang ---")
    print("1. Biner, 2. Oktal, 3. Heksa")
    
    try:
        p_basis = int(input("Pilih Basis (1-3): "))  # pilih basis
        
        map_b = {1: 2, 2: 8, 3: 16}
        nama_b = {1: "Biner", 2: "Oktal", 3: "Heksa"}
        
        bas = map_b[p_basis]  # ambil nilai basis
        angka1 = input(f"Angka ke-1 ({nama_b[p_basis]}): ").upper()
        op = input("Simbol (+ atau -): ")
        angka2 = input(f"Angka ke-2 ({nama_b[p_basis]}): ").upper()
        
        hasil, box, d1, d2, d_akhir = itung_basis_campur(angka1, angka2, op, bas)
        
        print(f"\nProses ({nama_b[p_basis]}):")
        for baris in box:
            print(baris)
        
        print(f"\nCek Desimal:")
        print(f"{d1} {op} {d2} = {d_akhir}")
        
    except:
        print("Terjadi kesalahan input!")


def main():  # fungsi utama program
    while True:  # looping supaya menu terus muncul
        print("\n=== KALKULATOR BASIS BILANGAN ===")
        print("1. Konversi")
        print("2. Aritmatika")
        print("3. Keluar")
        
        pilihan = input("\nMilih nomor: ")
        
        if pilihan == '1':
            menu_ubah_basis()
        elif pilihan == '2':
            menu_itungan()
        elif pilihan == '3':
            print("Program selesai.")
            break
        else:
            print("Pilih sesuai menu ya.")


if __name__ == "__main__":  # supaya jalan saat file dieksekusi
    main()