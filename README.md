# Pertemuan 13 - Debugging, Tracing, dan Testing

**Nama:** Aulia Sifa Maulani Rahayu  
**NIM:** 2225250008  
**Kelas:** 3A  

---

## Kasus
Program yang diuji adalah program pengolahan data nilai mahasiswa yang memiliki 3 fungsi utama:
1. `hitung_rata_rata(nilai)`: Menghitung rata-rata dari sekumpulan nilai.
2. `status(nilai)`: Menentukan status kelulusan berdasarkan nilai (Batas lulus: 60).
3. `nilai_tertinggi(nilai)`: Mencari nilai tertinggi dari sekumpulan nilai.

Program awal mengalami beberapa *logical error* (bug logika) dan penanganan edge case yang belum tepat.

---

## Test Case (Pengujian Awal)

| ID | Target | Input | Expected | Actual Awal | Status |
|---|---|---|---|---|---|
| T1 | rata-rata | `[80, 60, 90, 70]` | 75.0 | 60.0 | FAIL |
| T2 | rata-rata | `[100, 80]` | 90.0 | 36.0 | FAIL |
| T3 | status | `60` | Lulus | Tidak lulus | FAIL |
| T4 | status | `59` | Tidak lulus | Tidak lulus | PASS |
| T5 | tertinggi | `[80, 60, 90, 70]` | 90 | 0 | FAIL |
| T6 | rata-rata (kosong) | `[]` | 0 | ZeroDivisionError | FAIL |

---

## Bug Report

### Bug 01: Pembagi Konstan pada `hitung_rata_rata`
* **Gejala:** Hasil rata-rata selalu salah jika jumlah elemen list tidak sama dengan 5.
* **Test Case:** T1, T2
* **Lokasi:** `praktik/praktik_4_debugging.py`, fungsi `hitung_rata_rata()`
* **Akar Penyebab:** Nilai pembagi di-hardcode dengan angka `5` (`sum(nilai) / 5`), bukan menyesuaikan panjang list (`len(nilai)`).
* **Perbaikan:** Mengubah pembagi menjadi `len(nilai)` dan menambahkan kondisi pengecekan jika list kosong.

### Bug 02: Operator Pembanding pada Batas Kelulusan `status`
* **Gejala:** Nilai `60` dianggap "Tidak lulus", padahal batas kelulusan adalah `>= 60`.
* **Test Case:** T3
* **Lokasi:** `praktik/praktik_4_debugging.py`, fungsi `status()`
* **Akar Penyebab:** Menggunakan operator strictly greater than (`> 60`) sehingga nilai `60` tidak masuk kriteria lulus.
* **Perbaikan:** Mengubah operator menjadi `>= 60`.

### Bug 03: Inisialisasi dan Operator Pembanding pada `nilai_tertinggi`
* **Gejala:** Fungsi mengembalikan `0` bukannya nilai tertinggi dari list.
* **Test Case:** T5
* **Lokasi:** `praktik/praktik_4_debugging.py`, fungsi `nilai_tertinggi()`
* **Akar Penyebab:** Variable `tertinggi` diinisialisasi dengan `0` dan pembandingnya menggunakan `<` (`if x < tertinggi`). Ini menyebabkan nilai tidak pernah terbarui secara benar untuk mencari maximum.
* **Perbaikan:** Inisialisasi `tertinggi` dengan elemen pertama `nilai[0]`, lalu iterasi dari elemen berikutnya dengan operator `>`.

---

## Retest (Hasil Pengujian Setelah Perbaikan)

| ID | Target | Input | Expected | Actual Akhir | Status |
|---|---|---|---|---|---|
| T1 | rata-rata | `[80, 60, 90, 70]` | 75.0 | 75.0 | PASS |
| T2 | rata-rata | `[100, 80]` | 90.0 | 90.0 | PASS |
| T3 | status | `60` | Lulus | Lulus | PASS |
| T4 | status | `59` | Tidak lulus | Tidak lulus | PASS |
| T5 | tertinggi | `[80, 60, 90, 70]` | 90 | 90 | PASS |
| T6 | rata-rata (kosong) | `[]` | 0 | 0 | PASS |

---
## Program yang Diuji

Fungsi yang diuji adalah operasi statistik pada list nilai, yaitu rata-rata dan nilai tertinggi. Operasi ini sama dengan yang dipakai pada program Bagian 01 (Pertemuan 09, list).

## Test Case Tambahan (Input Tidak Valid)

| ID | Target | Input | Expected | Actual | Status |
|----|--------|-------|----------|--------|--------|
| T7 | rata-rata (data bukan angka) | `[80, "90", 70]` | TypeError | TypeError | PASS |

## Tracing: `nilai_tertinggi([80, 60, 90, 70])`

Versi sesudah perbaikan (`tertinggi = nilai[0]`, operator `>`):

| Langkah | x | Kondisi `x > tertinggi` | tertinggi |
|---------|---|-------------------------|-----------|
| awal | - | - | 80 |
| 1 | 60 | 60 > 80 = False | 80 |
| 2 | 90 | 90 > 80 = True | 90 |
| 3 | 70 | 70 > 90 = False | 90 |

Hasil akhir: **90**.

Versi sebelum perbaikan (`tertinggi = 0`, operator `<`):

| Langkah | x | Kondisi `x < tertinggi` | tertinggi |
|---------|---|-------------------------|-----------|
| awal | - | - | 0 |
| 1 | 80 | 80 < 0 = False | 0 |
| 2 | 60 | 60 < 0 = False | 0 |
| 3 | 90 | 90 < 0 = False | 0 |
| 4 | 70 | 70 < 0 = False | 0 |

Hasil akhir: **0** (salah). Nilai tidak pernah berubah karena kondisi tidak pernah terpenuhi.

## Potongan Kode Sebelum dan Sesudah Perbaikan

**Bug 01: pembagi konstan**
```python
# Sebelum
def hitung_rata_rata(nilai):
    return sum(nilai) / 5

# Sesudah
def hitung_rata_rata(nilai):
    if not nilai:
        return 0.0
    return sum(nilai) / len(nilai)
```

**Bug 02: batas kelulusan**
```python
# Sebelum
def status(nilai):
    if nilai > 60:
        return "Lulus"
    return "Tidak lulus"

# Sesudah
def status(nilai):
    if nilai >= 60:
        return "Lulus"
    return "Tidak lulus"
```

**Bug 03: nilai tertinggi**
```python
# Sebelum
def nilai_tertinggi(nilai):
    tertinggi = 0
    for x in nilai:
        if x < tertinggi:
            tertinggi = x
    return tertinggi

# Sesudah
def nilai_tertinggi(nilai):
    if not nilai:
        return None
    tertinggi = nilai[0]
    for x in nilai[1:]:
        if x > tertinggi:
            tertinggi = x
    return tertinggi
```

## Cara Menjalankan

Buka terminal dan jalankan perintah berikut:
```bash
python3 praktik/praktik_4_debugging.py
```

Untuk menjalankan latihan tambahan:
```bash
python3 kasus/kasus_01_batas_kelulusan.py
python3 latihan/01_trace_loop.py
python3 latihan/03_test_case.py
```

---

## Refleksi
Teknik debugging yang paling membantu saya adalah **kombinasi Tracing Manual & VS Code Debugger (Breakpoint/Step Into)** serta **penyusunan Test Case Batas**. Dengan membuat test case batas (seperti nilai 60), bug logika yang tersembunyi dapat dibuktikan secara objektif sebelum perbaikan dilakukan.
