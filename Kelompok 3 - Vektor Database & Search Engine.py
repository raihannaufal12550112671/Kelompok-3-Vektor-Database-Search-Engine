# Modul 3 - Vektor Database & Search Engine
# Kelompok 3 : 1) Arib Alhasbi
#              2) Elbra Ilhamdi Akbar
#              3) Icha Arsyika 
#              4) Muhammad Royhan 
#              5) Mutiara Putri Salim
#              6) Raihan Naufal
#              7) Sadrun Hafiz Al Malayri     

import numpy as np
from tabulate import tabulate
import matplotlib.pyplot as plt

# ==========================================
# VEKTOR SELERA FILM
# Format:
# [Action, Sci-Fi, Romance, Comedy]
# ==========================================

andi = np.array([5, 5, 1, 1])

# Budi:
# Skala kecil tetapi arah seleranya mirip dengan Andi
budi = np.array([1, 1, 0, 0])

# Citra awal:
# Selera berlawanan
citra = np.array([1, 1, 5, 5])

# Citra baru:
# Hampir sama dengan Andi
citra_baru = np.array([5, 5, 1, 0.8])


# ==========================================
# FUNGSI COSINE SIMILARITY
# ==========================================

def hitung_kemiripan_sudut(v1, v2):
    return np.dot(v1, v2) / (
        np.linalg.norm(v1) * np.linalg.norm(v2)
    )


# ==========================================
# FUNGSI JARAK EUCLIDEAN
# ==========================================

def hitung_jarak(v1, v2):
    return np.linalg.norm(v1 - v2)


# ==========================================
# PERHITUNGAN
# ==========================================

jarak_ab = hitung_jarak(andi, budi)

cosine_ab = hitung_kemiripan_sudut(andi, budi)

cosine_ac = hitung_kemiripan_sudut(
    andi,
    citra_baru
)


# ==========================================
# TABEL DATA VEKTOR
# ==========================================

data_vektor = [
    ["Andi", andi[0], andi[1], andi[2], andi[3]],
    ["Budi", budi[0], budi[1], budi[2], budi[3]],
    ["Citra Awal", citra[0], citra[1], citra[2], citra[3]],
    ["Citra Baru", citra_baru[0], citra_baru[1], citra_baru[2], citra_baru[3]],
]

header_vektor = [
    "Nama",
    "Action",
    "Sci-Fi",
    "Romance",
    "Comedy"
]

print("\n=== DATA VEKTOR SELERA FILM ===")

print(
    tabulate(
        data_vektor,
        headers=header_vektor,
        tablefmt="grid"
    )
)


# ==========================================
# TABEL HASIL PERHITUNGAN
# ==========================================

hasil = [
    ["Jarak Euclidean Andi-Budi", f"{jarak_ab:.4f}"],
    ["Cosine Similarity Andi-Budi", f"{cosine_ab:.4f}"],
    ["Cosine Similarity Andi-Citra Baru", f"{cosine_ac:.4f}"]
]

print("\n=== HASIL PERHITUNGAN ===")

print(
    tabulate(
        hasil,
        headers=["Perhitungan", "Hasil"],
        tablefmt="fancy_grid"
    )
)


# ==========================================
# PENJELASAN
# ==========================================

penjelasan = [
    ["Euclidean Distance",
     "Mengukur jarak antar nilai vektor"],

    ["Cosine Similarity",
     "Mengukur kemiripan arah/pola selera"],

    ["Kesimpulan",
     "Cosine lebih cocok untuk sistem rekomendasi"]
]

print("\n=== PENJELASAN ===")

print(
    tabulate(
        penjelasan,
        headers=["Metode", "Keterangan"],
        tablefmt="rounded_grid"
    )
)


# ==========================================
# GRAFIK SELERA FILM
# ==========================================

genre = ["Action", "Sci-Fi", "Romance", "Comedy"]

plt.figure(figsize=(10, 6))

plt.plot(
    genre,
    andi,
    marker='o',
    linewidth=3,
    label='Andi'
)

plt.plot(
    genre,
    budi,
    marker='o',
    linewidth=3,
    label='Budi'
)

plt.plot(
    genre,
    citra,
    marker='o',
    linewidth=3,
    label='Citra Awal'
)

plt.plot(
    genre,
    citra_baru,
    marker='o',
    linewidth=3,
    linestyle='--',
    label='Citra Baru'
)

plt.title("Grafik Perbandingan Selera Film")

plt.xlabel("Genre Film")

plt.ylabel("Nilai Kesukaan")

plt.legend()

plt.grid(True)

plt.show()


# ==========================================
# GRAFIK COSINE SIMILARITY
# ==========================================

kategori = [
    "Andi-Budi",
    "Andi-Citra Baru"
]

nilai = [
    cosine_ab,
    cosine_ac
]

plt.figure(figsize=(8, 5))

plt.bar(kategori, nilai)

plt.title("Perbandingan Cosine Similarity")

plt.ylabel("Nilai Similarity")

plt.ylim(0, 1.1)

for i, v in enumerate(nilai):
    plt.text(i, v + 0.02, f"{v:.4f}", ha='center')

plt.show()
