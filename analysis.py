import pandas as pd

# Baca dataset
df = pd.read_csv("D:/movie-analysis/imdb_small (1).csv")

# Tampilkan 5 data pertama
print("5 data pertama:")
print(df.head())

# Info sederhana
print("\nJumlah baris:", len(df))
print("Kolom yang tersedia:", list(df.columns))

# cek 5 data teratas
df.head()
print("=== 5 Data Pertama ===")
print(df.head(), "\n")

# lihat info kolom
df.info()
print("=== Info Dataset ===")
print(df.info(), "\n")

# cek nilai yang hilang
df.isnull().sum()
print("=== Cek Missing Values ===")
print(df.isnull().sum(), "\n")

# lihat statistik dasar
df.describe()
print("=== Statistik Dasar ===")
print(df.describe(), "\n")

# MULAI ANALISIS
# Film dengan rating tertinggi
df.sort_values("Rating", ascending=False).head(10)
print("=== 5 Film dengan Rating Tertinggi ===")
print(df.sort_values("Rating", ascending=False).head(5), "\n")

# rata rata rating
df["Rating"].mean()
print("=== Rata-rata Rating ===")
print(df["Rating"].mean(), "\n")

# Genre yang paling banyak muncul
df["Genre"].value_counts()
print("=== Genre Terbanyak ===")
print(df["Genre"].value_counts(), "\n")

# Tahun rilis terbanyak
df["Year"].value_counts().head()
print("=== Tahun Rilis Terbanyak ===")
print(df["Year"].value_counts().head(), "\n")

import matplotlib.pyplot as plt

# --- Grafik Top 5 Film dengan Rating Tertinggi ---
top5 = df.sort_values("Rating", ascending=False).head(5)

plt.figure(figsize=(10, 6))
plt.barh(top5["Title"], top5["Rating"])
plt.xlabel("Rating")
plt.title("Top 5 Movies by Rating")
plt.gca().invert_yaxis()  # biar ranking tertinggi di atas
plt.show()

plt.figure(figsize=(10, 6))
df["Genre"].value_counts().plot(kind="bar")
plt.title("Jumlah Film per Genre")
plt.xlabel("Genre")
plt.ylabel("Jumlah")
plt.show()

plt.figure(figsize=(10, 6))
plt.hist(df["Rating"], bins=5)
plt.title("Distribusi Rating Film")
plt.xlabel("Rating")
plt.ylabel("Frekuensi")
plt.show()

