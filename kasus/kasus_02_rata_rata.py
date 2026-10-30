# Kasus 02 - Bug Rata-Rata
def hitung_rata_rata(nilai):
    if not nilai:
        return 0
    return sum(nilai) / len(nilai)

if __name__ == "__main__":
    print("Rata-rata:", hitung_rata_rata([80, 60, 90, 70]))
