import streamlit as st

st.title("🔢 Kalkulator Sederhana")

# Input angka
a = st.number_input("Masukkan angka pertama", value=0.0)
b = st.number_input("Masukkan angka kedua", value=0.0)

# Pilih operasi
operasi = st.selectbox(
    "Pilih operasi",
    ("Tambah (+)", "Kurang (-)", "Kali (×)", "Bagi (÷)")
)

# Tombol hitung
if st.button("Hitung"):
    if operasi == "Tambah (+)":
        hasil = a + b
    elif operasi == "Kurang (-)":
        hasil = a - b
    elif operasi == "Kali (×)":
        hasil = a * b
    elif operasi == "Bagi (÷)":
        if b != 0:
            hasil = a / b
        else:
            hasil = "Error: Pembagian dengan nol!"

    st.success(f"Hasil: {hasil}")
