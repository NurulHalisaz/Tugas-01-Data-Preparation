import pandas as pd
import os

# =========================
# 0. Load Dataset
# =========================
file_csv = "climate_change_dataset.csv"
file_xlsx = "climate_change_dataset.xlsx"

if os.path.exists(file_csv):
    df = pd.read_csv(file_csv)
    print(f"Dataset berhasil dibaca dari {file_csv}")
elif os.path.exists(file_xlsx):
    df = pd.read_excel(file_xlsx)
    print(f"Dataset berhasil dibaca dari {file_xlsx}")
else:
    raise FileNotFoundError("File dataset tidak ditemukan! Pastikan ada file CSV/XLSX.")

print("=== Data Awal ===")
print(df.head())

# =========================
# 1. Integrasi Data
# =========================
print("\n=== Info Dataset ===")
print(df.info())

print("\n=== Jumlah Missing Value ===")
print(df.isnull().sum())

# Simpan hasil integrasi
df.to_csv("data_integrasi.csv", index=False)
print("\n>>> File data_integrasi.csv berhasil disimpan")

# =========================
# 2. Analisis Data
# =========================
avg_temp = df.groupby("Year")["Avg Temperature (°C)"].mean()
avg_co2 = df.groupby("Year")["CO2 Emissions (Tons/Capita)"].mean()

corr = df[[
    "Avg Temperature (°C)",
    "CO2 Emissions (Tons/Capita)",
    "Sea Level Rise (mm)",
    "Rainfall (mm)",
    "Renewable Energy (%)",
    "Forest Area (%)"
]].corr()

# Simpan hasil analisis
hasil_analisis = pd.DataFrame({
    "Rata-rata Suhu": avg_temp,
    "Rata-rata Emisi CO2": avg_co2
})
hasil_analisis.to_csv("hasil_analisis.csv")
corr.to_csv("korelasi_variabel.csv")

print("\n>>> File hasil_analisis.csv dan korelasi_variabel.csv berhasil disimpan")

# =========================
# 3. Validasi Data
# =========================
invalid_data = df[
    (df["Avg Temperature (°C)"] < -50) |
    (df["CO2 Emissions (Tons/Capita)"] < 0) |
    (df["Sea Level Rise (mm)"] < 0) |
    (df["Rainfall (mm)"] < 0) |
    (df["Population"] < 0)
]

invalid_year = df[(df["Year"] < 2000) | (df["Year"] > 2024)]

invalid_percentage = df[
    (df["Renewable Energy (%)"] < 0) | (df["Renewable Energy (%)"] > 100) |
    (df["Forest Area (%)"] < 0) | (df["Forest Area (%)"] > 100)
]

duplicates = df[df.duplicated(subset=["Year", "Country"], keep=False)]

extreme_temp = df[(df["Avg Temperature (°C)"] < -50) | (df["Avg Temperature (°C)"] > 60)]

invalid_population = df[(df["Population"] <= 0) | (df["Population"] > 10_000_000_000)]

# Gabungkan hasil validasi ke Excel (multi-sheet)
with pd.ExcelWriter("hasil_validasi.xlsx") as writer:
    invalid_data.to_excel(writer, sheet_name="Nilai Tidak Masuk Akal", index=False)
    invalid_year.to_excel(writer, sheet_name="Tahun Tidak Valid", index=False)
    invalid_percentage.to_excel(writer, sheet_name="Persentase Tidak Valid", index=False)
    duplicates.to_excel(writer, sheet_name="Duplikat", index=False)
    extreme_temp.to_excel(writer, sheet_name="Suhu Ekstrem", index=False)
    invalid_population.to_excel(writer, sheet_name="Populasi Tidak Wajar", index=False)

print("\n>>> File hasil_validasi.xlsx berhasil disimpan")

# =========================
# 4. Final Dataset (Valid)
# =========================
df_valid = df.drop_duplicates(subset=["Year", "Country"])
df_valid.to_csv("data_validasi.csv", index=False)

print("\n>>> File data_validasi.csv berhasil disimpan")