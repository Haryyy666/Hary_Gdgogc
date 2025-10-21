#  Tebak Angka Rahasia


angka_rahasia = 7      
tebakan = 0            
percobaan = 0          

print("=== Permainan Tebak Angka ===")
print("Saya punya angka antara 1 sampai 10. Coba tebak!")

while tebakan != angka_rahasia:
    tebakan = int(input("Masukkan tebakanmu: "))
    percobaan += 1  

    if tebakan < angka_rahasia:
        print("Terlalu kecil! Coba lagi.")
    elif tebakan > angka_rahasia:
        print("Terlalu besar! Coba lagi.")
    else:
        print(f"Selamat! Kamu berhasil menebak dalam {percobaan} percobaan.")

print("Permainan selesai.")
