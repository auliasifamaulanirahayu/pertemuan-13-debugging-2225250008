# Latihan 03 - Pengetesan Test Case
def status_lulus(nilai):
    if nilai >= 60:
        return "Lulus"
    return "Tidak lulus"

# Test cases
test_cases = [
    (59, "Tidak lulus"),
    (60, "Lulus"),
    (61, "Lulus")
]

for nilai, expected in test_cases:
    actual = status_lulus(nilai)
    status_test = "PASS" if actual == expected else "FAIL"
    print(f"Input: {nilai} | Expected: {expected} | Actual: {actual} | Status: {status_test}")
