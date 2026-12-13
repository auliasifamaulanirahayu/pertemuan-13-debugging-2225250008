# Praktik 4: Investigasi dan Perbaikan Bug
# Nama: Aulia Sifa Maulani Rahayu
# NIM : 2225250008
# Kelas: 3A

def hitung_rata_rata(nilai):
    if not nilai:
        return 0.0
    return sum(nilai) / len(nilai)

def status(nilai):
    if nilai >= 60:
        return "Lulus"
    return "Tidak lulus"

def nilai_tertinggi(nilai):
    if not nilai:
        return None
    tertinggi = nilai[0]
    for x in nilai[1:]:
        if x > tertinggi:
            tertinggi = x
    return tertinggi

if __name__ == "__main__":
    nilai = [80, 60, 90, 70]
    
    print("--- HASIL EKSEKUSI PROGRAM SETELAH PERBAIKAN ---")
    print("Rata-rata:", hitung_rata_rata(nilai))
    print("Status 60:", status(60))
    print("Tertinggi:", nilai_tertinggi(nilai))
    
    print("\n--- JALANKAN TEST CASE AUTOMATION ---") 
    tests = [
        ("T1", "rata-rata", [80, 60, 90, 70], 75.0, hitung_rata_rata([80, 60, 90, 70])),
        ("T2", "rata-rata", [100, 80], 90.0, hitung_rata_rata([100, 80])),
        ("T3", "status", 60, "Lulus", status(60)),
        ("T4", "status", 59, "Tidak lulus", status(59)),
        ("T5", "tertinggi", [80, 60, 90, 70], 90, nilai_tertinggi([80, 60, 90, 70])),
        ("T6", "rata-rata (kosong)", [], 0.0, hitung_rata_rata([]))
    ]
    
    for id_test, target, inp, expected, actual in tests:
        pass_fail = "PASS" if actual == expected else "FAIL"
        print(f"[{pass_fail}] {id_test} ({target}) - Input: {inp} | Expected: {expected} | Actual: {actual}")
    print()
    print("--- TEST INPUT TIDAK VALID ---")
    try:
        hitung_rata_rata([80, "90", 70])
        print("[FAIL] T7 seharusnya menimbulkan error")
    except TypeError:
        print("[PASS] T7 (input tidak valid) - TypeError berhasil ditangkap")
