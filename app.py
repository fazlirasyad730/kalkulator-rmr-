import streamlit as st

st.title("Kalkulator RMR - Analisis Massa Batuan")
st.write("Tugas Besar Berpikir Komputasional - Kelompok 1")
st.write("---")

lokasi = st.text_input("Masukkan Nama Titik Bor / Lokasi:", "Titik Bor 1")

st.header("Input Parameter Lapangan")

ucs = st.number_input("1. Nilai Kuat Tekan Batuan / UCS (MPa):", min_value=0.0, value=50.0)
if ucs > 250:
    skor_ucs = 15
elif ucs > 100:
    skor_ucs = 12
elif ucs > 50:
    skor_ucs = 7
elif ucs > 25:
    skor_ucs = 4
elif ucs > 5:
    skor_ucs = 2
elif ucs > 1:
    skor_ucs = 1
else:
    skor_ucs = 0

rqd = st.number_input("2. Nilai RQD (%):", min_value=0.0, max_value=100.0, value=70.0)
if rqd >= 90:
    skor_rqd = 20
elif rqd >= 75:
    skor_rqd = 17
elif rqd >= 50:
    skor_rqd = 13
elif rqd >= 25:
    skor_rqd = 8
else:
    skor_rqd = 3

pilih_spasi = st.selectbox(
    "3. Jarak Antar Kekar (Spasi):",
    ["Sangat Lebar (> 2 m)", "Lebar (0.6 - 2 m)", "Sedang (200 - 600 mm)", "Rapat (60 - 200 mm)", "Sangat Rapat (< 60 mm)"]
)
if pilih_spasi == "Sangat Lebar (> 2 m)":
    skor_spasi = 20
elif pilih_spasi == "Lebar (0.6 - 2 m)":
    skor_spasi = 15
elif pilih_spasi == "Sedang (200 - 600 mm)":
    skor_spasi = 10
elif pilih_spasi == "Rapat (60 - 200 mm)":
    skor_spasi = 8
else:
    skor_spasi = 5

pilih_kondisi = st.selectbox(
    "4. Kondisi Permukaan Kekar:",
    [
        "Sangat kasar, tidak menerus, rapat",
        "Agak kasar, celah < 1 mm, agak lapuk",
        "Agak kasar, celah < 1 mm, sangat lapuk",
        "Licin atau terisi lempung < 5 mm",
        "Terisi lempung lunak > 5 mm atau terbuka > 5 mm"
    ]
)
if pilih_kondisi == "Sangat kasar, tidak menerus, rapat":
    skor_kondisi = 30
elif pilih_kondisi == "Agak kasar, celah < 1 mm, agak lapuk":
    skor_kondisi = 25
elif pilih_kondisi == "Agak kasar, celah < 1 mm, sangat lapuk":
    skor_kondisi = 20
elif pilih_kondisi == "Licin atau terisi lempung < 5 mm":
    skor_kondisi = 10
else:
    skor_kondisi = 0

pilih_air = st.selectbox(
    "5. Kondisi Air Tanah:",
    ["Kering", "Lembap", "Basah", "Menetes", "Mengalir"]
)
if pilih_air == "Kering":
    skor_air = 15
elif pilih_air == "Lembap":
    skor_air = 10
elif pilih_air == "Basah":
    skor_air = 7
elif pilih_air == "Menetes":
    skor_air = 4
else:
    skor_air = 0

st.write("---")

if st.button("Hitung Nilai RMR"):
    total = skor_ucs + skor_rqd + skor_spasi + skor_kondisi + skor_air

    if total >= 81:
        kelas = "Kelas I (Sangat Baik)"
        saran = "Aman digali penuh. Tidak perlu penyangga khusus."
    elif total >= 61:
        kelas = "Kelas II (Baik)"
        saran = "Gali penuh, pasang rockbolt panjang 3 m dengan jarak 2.5 m."
    elif total >= 41:
        kelas = "Kelas III (Sedang)"
        saran = "Gali bertahap, pasang rockbolt 4 m jarak 1.5-2 m dan shotcrete 50-100 mm."
    elif total >= 21:
        kelas = "Kelas IV (Buruk)"
        saran = "Gali bertahap pendek, pasang rockbolt rapat, shotcrete tebal, dan penyangga baja."
    else:
        kelas = "Kelas V (Sangat Buruk)"
        saran = "Sangat rawan runtuh! Wajib pakai penyangga baja berat dan shotcrete tebal."

    st.header("Hasil Perhitungan")
    st.write("Lokasi:", lokasi)
    st.write("Total Skor RMR:", total, "dari 100")
    st.write("Kategori Batuan:", kelas)
    st.write("Rekomendasi Penyangga:", saran)

    st.subheader("Grafik Skor Tiap Parameter")
    st.text(f"1. UCS     : {'█' * skor_ucs} ({skor_ucs}/15)")
    st.text(f"2. RQD     : {'█' * skor_rqd} ({skor_rqd}/20)")
    st.text(f"3. Spasi   : {'█' * skor_spasi} ({skor_spasi}/20)")
    st.text(f"4. Kondisi : {'█' * skor_kondisi} ({skor_kondisi}/30)")
    st.text(f"5. Air     : {'█' * skor_air} ({skor_air}/15)")