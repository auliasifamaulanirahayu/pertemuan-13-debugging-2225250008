# Kasus 03 - Penanganan File Nilai
def baca_file_nilai(nama_file):
    try:
        with open(nama_file, 'r') as file:
            data = [float(line.strip()) for line in file if line.strip()]
            return data
    except FileNotFoundError:
        print(f"Error: File '{nama_file}' tidak ditemukan.")
        return []
    except ValueError:
        print("Error: Terjadi kesalahan konversi tipe data pada file.")
        return []

if __name__ == "__main__":
    nilai = baca_file_nilai("data/nilai.txt")
    print("Data ter-baca:", nilai)
