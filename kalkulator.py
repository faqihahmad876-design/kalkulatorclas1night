import streamlit as st

# Judul aplikasi
st.title("Kalkulator Sederhana 🧮")

# Input angka
st.write("Masukkan dua angka:")
angka1 = st.number_input("Angka pertama", value=0.0)
angka2 = st.number_input("Angka kedua", value=0.0)

# Pilihan operasi
operasi = st.selectbox(
    "Pilih operasi",
    ["Penjumlahan (+)", "Pengurangan (-)", "Perkalian (×)", "Pembagian (÷)"]
)

# Tombol hitung
if st.button("Hitung"):
    if operasi == "Penjumlahan (+)":
        hasil = angka1 + angka2
        st.success(f"Hasil: {hasil}")

    elif operasi == "Pengurangan (-)":
        hasil = angka1 - angka2
        st.success(f"Hasil: {hasil}")

    elif operasi == "Perkalian (×)":
        hasil = angka1 * angka2
        st.success(f"Hasil: {hasil}")

    elif operasi == "Pembagian (÷)":
        if angka2 != 0:
            hasil = angka1 / angka2
            st.success(f"Hasil: {hasil}")
        else:
            st.error("Error: Pembagian dengan nol tidak diperbolehkan!")
