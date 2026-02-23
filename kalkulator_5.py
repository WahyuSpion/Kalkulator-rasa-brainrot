# ============================================
# KALKULATOR IP ADDRESS & SUBNETTING
# Soal Bonus - Program Terpisah
# ============================================

def ip_ke_biner(ip_string):
    """
    Fungsi buat ngubah IP address dari desimal ke biner.
    Contoh: 192.168.1.1 jadi 11000000.10101000.00000001.00000001
    """
    try:
        # Pecah IP berdasarkan titik (.)
        octets = ip_string.split('.')
        
        # IP harus punya 4 bagian
        if len(octets) != 4:
            return None
        
        biner_octets = []
        for octet in octets:
            nilai = int(octet)
            # Setiap bagian IP nggak boleh kurang dari 0 atau lebih dari 255
            if nilai < 0 or nilai > 255:
                return None
            # Ubah ke biner, lalu pastikan panjangnya 8 digit (tambah 0 di depan kalau kurang)
            biner = bin(nilai)[2:].zfill(8)
            biner_octets.append(biner)
        
        # Gabungin lagi pakai titik
        return '.'.join(biner_octets)
    except:
        return None

def hitung_subnet_mask(prefix):
    """
    Fungsi buat ngitung subnet mask dari prefix length.
    Contoh: /24 jadi 255.255.255.0
    Konsepnya: Prefix itu jumlah bit '1', sisanya bit '0'
    """
    if prefix < 0 or prefix > 32:
        return None
    
    # Bikin string biner: sebanyak 'prefix' buah '1', sisanya '0' sampai 32 bit
    biner_mask = '1' * prefix + '0' * (32 - prefix)
    
    # Pecah jadi 4 bagian (8 bit masing-masing) buat diubah ke desimal
    octets = []
    for i in range(0, 32, 8):
        octet_biner = biner_mask[i:i+8]
        # Ubah biner ke desimal
        octet_desimal = int(octet_biner, 2)
        octets.append(str(octet_desimal))
    
    return '.'.join(octets)

def hitung_network_broadcast(ip_string, prefix):
    """
    Fungsi inti buat ngitung Network Address dan Broadcast Address.
    Ini yang paling penting dalam subnetting.
    """
    try:
        # Pecah IP jadi 4 octet angka
        octets = [int(x) for x in ip_string.split('.')]
        
        # Bikin pola mask biner (1 untuk network, 0 untuk host)
        biner_mask = '1' * prefix + '0' * (32 - prefix)
        
        # Ubah IP user jadi biner 32 bit panjangnya
        ip_biner = ''
        for octet in octets:
            ip_biner += bin(octet)[2:].zfill(8)
        
        # 1. Network Address = IP di-AND-kan dengan Subnet Mask
        # Kalau mask-nya 1, ikutkan bit IP. Kalau mask-nya 0, jadiin 0.
        network_biner = ''
        for i in range(32):
            if biner_mask[i] == '1':
                network_biner += ip_biner[i]
            else:
                network_biner += '0'
        
        # 2. Broadcast Address = Network Address + semua bit host jadi 1
        # Kalau mask-nya 1, ikutkan bit IP. Kalau mask-nya 0, jadiin 1.
        broadcast_biner = ''
        for i in range(32):
            if biner_mask[i] == '1':
                broadcast_biner += ip_biner[i]
            else:
                broadcast_biner += '1'
        
        # Fungsi kecil buat ngubah biner 32 bit balik ke IP desimal
        def biner_ke_ip(biner_str):
            octets = []
            for i in range(0, 32, 8):
                octet_biner = biner_str[i:i+8]
                octets.append(str(int(octet_biner, 2)))
            return '.'.join(octets)
        
        network_addr = biner_ke_ip(network_biner)
        broadcast_addr = biner_ke_ip(broadcast_biner)
        
        # 3. Hitung jumlah host yang tersedia
        # Rumus: 2^(sisa bit) - 2 (dikurang 2 karena alamat network & broadcast nggak bisa dipakai)
        host_bits = 32 - prefix
        if host_bits <= 1:
            jumlah_host = 0  # Kalau /31 atau /32, practically nggak ada host usable
        else:
            jumlah_host = (2 ** host_bits) - 2
        
        return network_addr, broadcast_addr, jumlah_host
    
    except:
        return None, None, None

def tampilkan_hasil(ip, prefix, subnet, network, broadcast, host, ip_biner, mask_biner): # fungsi buat nampilin hasil dengan rapi biar enak dibaca
    """
    Fungsi buat nampilin hasil dengan rapi biar enak dibaca.
    """
    print("\n" + "="*60)
    print("           HASIL KALKULASI IP ADDRESS")
    print("="*60)
    print(f"IP Address      : {ip}")
    print(f"Prefix Length   : /{prefix}")
    print(f"Subnet Mask     : {subnet}")
    print(f"Network Address : {network}")
    print(f"Broadcast Addr  : {broadcast}")
    print(f"Host Tersedia   : {host} host")
    print(f"IP dalam Biner  : {ip_biner}")
    print("="*60)
    
    print(f"\nSubnet Mask (Biner):")
    # Tampilkan biner mask per 8 bit biar gampang dibaca
    for i in range(0, 32, 8):
        print(f"  {mask_biner[i:i+8]}", end=" ")
    print("\n" + "="*60)

def main(): # fungsi utama program 
    """
    Fungsi utama program. Jalan terus sampai user mau keluar.
    """
    print("\n" + "="*60)
    print("       KALKULATOR IP ADDRESS & SUBNETTING")
    print("           (Program Standalone)")
    print("="*60)
    
    while True:
        print("\nMenu:")
        print("1. Hitung IP & Subnet")
        print("0. Keluar")
        
        pilihan = input("\nPilih: ")
        
        if pilihan == '0':
            print("\nTerima kasih! Sampai jumpa lagi \n")
            break
        
        elif pilihan == '1':
            try:
                # Minta input dari user
                ip_input = input("Masukkan IP Address (contoh: 192.168.1.1): ").strip()
                prefix_input = input("Masukkan Prefix Length (contoh: 24): ").strip()
                
                # Validasi prefix harus angka
                prefix = int(prefix_input)
                if prefix < 0 or prefix > 32:
                    print("✗ Error: Prefix harus antara 0 sampai 32!")
                    continue
                
                # Validasi format IP
                ip_biner = ip_ke_biner(ip_input)
                if ip_biner is None:
                    print("✗ Error: Format IP address tidak valid!")
                    print("   Harus 4 octet, angka 0-255 (contoh: 192.168.1.1)")
                    continue
                
                # Proses perhitungan
                subnet_mask = hitung_subnet_mask(prefix)
                network, broadcast, host_count = hitung_network_broadcast(ip_input, prefix)
                
                # Siapin biner mask buat tampilan
                mask_biner = '1' * prefix + '0' * (32 - prefix)
                
                # Tampilkan hasil
                tampilkan_hasil(ip_input, prefix, subnet_mask, network, broadcast, host_count, ip_biner, mask_biner)
                
            except ValueError:
                print("✗ Error: Masukkan angka yang valid untuk prefix!")
            except Exception as e:
                print(f"✗ Terjadi kesalahan: {e}")
        
        else:
            print("✗ Pilihan tidak valid. Pilih 1 atau 0.")

# Jalankan program kalau file ini langsung dijalankan
if __name__ == "__main__":
    main()