# Latihan 02 - Menelusuri Fungsi
def hitung_diskon(total, persen):
    diskon = total * persen / 100
    return total - diskon

if __name__ == "__main__":
    total_bayar = hitung_diskon(200000, 10)
    print("Total setelah diskon:", total_bayar)
