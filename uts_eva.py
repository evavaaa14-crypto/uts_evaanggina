# Ujian Tengah Semester Pendidikan Informatika 1A (Toko Serba Ada)
print("========== Selamat Datang di ==========")
print("          ~`Toko eva skin beauty`~           ")
print("    Kasir: eva anggina (260305024)      ")

pembeli = input("Nama Pembeli : ")
harga_toner, jumlah_toner = 45000, int(input("Jumlah Toner: "))
harga_facialwahs, jumlah_facialwahs = 35000, int(input("Jumlah facial wash: "))
status_member = input("Member (ya/tidak) : ").strip().lower() == "ya"
bayar = int(input("Uang Tunai (Rp) : "))

toner = harga_toner * jumlah_toner
facialwahs = harga_facialwahs * jumlah_facialwahs
subtotal = toner + facialwahs
pajak_ppn = subtotal * 0.11
total = round(subtotal + pajak_ppn)

dapat_voucher = (total >= 100000) and status_member
kembalian = bayar - total

print("\n========== STRUK PEMBELIAN ==========")
print(f"Kasir    : eva anggina (260305024)")
print(f"Pembeli  : {pembeli}")
print(f"toner    : {jumlah_toner} x Rp{harga_toner:,.0f} = Rp{toner:,.0f}")
print(f"facelwahs: {jumlah_facialwahs} x Rp{harga_facialwahs:,.0f} = Rp{facialwahs:,.0f}")
print(f"Subtotal : Rp{subtotal:,.0f}")
print(f"PPN 11%  : Rp{pajak_ppn:,.0f}")
print(f"Total    : Rp{total:,.0f}")
print("Dapat Voucher:", "Ya" if dapat_voucher else "Tidak")

if kembalian >= 0:
    print(f"Kembalian: Rp{kembalian:,.0f}")
    for nilai in [50000, 20000, 10000, 5000, 2000, 1000]:
        jumlah_lembar = kembalian // nilai
        kembalian = kembalian % nilai
        if jumlah_lembar > 0:
            print(f"Uang Rp{nilai}: {jumlah_lembar} lembar")
else:
    print(f"Uang kurang: Rp{abs(kembalian):,.0f}")
print("      Terima Kasih Telah Berbelanja      ")
