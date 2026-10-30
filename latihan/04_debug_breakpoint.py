# Latihan 04 - Debug Breakpoint
def rata_rata(data):
    if not data:
        return 0.0
    total = sum(data)
    return total / len(data)

if __name__ == "__main__":
    data_nilai = [80, 90, 70]
    print("Rata-rata:", rata_rata(data_nilai))
