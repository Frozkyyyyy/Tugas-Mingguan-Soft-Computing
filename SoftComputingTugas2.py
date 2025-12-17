import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

def run():
    st.title("Sistem Fuzzy Sugeno - Studi Kasus: Kepuasan Pelanggan")
    st.write("Berdasarkan jurnal *Implementasi Logika Fuzzy Metode Sugeno untuk Penentuan Tingkat Kepuasan Pelanggan (Yunita dkk, 2025)*")

    # --- Fungsi keanggotaan ---
    def trapezoid_left(x, a, b):
        if x <= a:
            return 1
        elif a < x <= b:
            return (b - x) / (b - a)
        else:
            return 0

    def trapezoid_right(x, a, b):
        if x >= b:
            return 1
        elif a <= x < b:
            return (x - a) / (b - a)
        else:
            return 0

    def triangle(x, a, b, c):
        if a <= x <= b:
            return (x - a) / (b - a)
        elif b < x <= c:
            return (c - x) / (c - b)
        else:
            return 0

    # --- Input dari user ---
    st.subheader("Masukkan Nilai Parameter (0 - 100)")
    kualitas = st.slider("Kualitas Produk", 0, 100, 75)
    harga = st.slider("Harga Produk", 0, 100, 45)

    # --- Fuzzifikasi ---
    μ_kualitas = {
        "buruk": trapezoid_left(kualitas, 0, 50),
        "cukup": triangle(kualitas, 40, 55, 70),
        "baik": trapezoid_right(kualitas, 60, 100)
    }

    μ_harga = {
        "murah": trapezoid_left(harga, 0, 30),
        "terjangkau": triangle(harga, 20, 40, 60),
        "mahal": trapezoid_right(harga, 50, 100)
    }

    # --- Basis Aturan Sugeno ---
    aturan = [
        ("buruk", "murah", 30),
        ("buruk", "terjangkau", 20),
        ("buruk", "mahal", 10),
        ("cukup", "murah", 50),
        ("cukup", "terjangkau", 60),
        ("cukup", "mahal", 70),
        ("baik", "murah", 100),
        ("baik", "terjangkau", 90),
        ("baik", "mahal", 80),
    ]

    # --- Inferensi (operator MIN) ---
    w = []  # bobot aturan (α)
    z = []  # output (nilai Sugeno)
    detail_inferensi = []

    for k, h, out in aturan:
        α = min(μ_kualitas[k], μ_harga[h])
        w.append(α)
        z.append(out)
        detail_inferensi.append({
            "Kualitas": k,
            "Harga": h,
            "α (min)": round(α, 3),
            "Output (z)": out
        })

    # --- Defuzzifikasi (rata-rata tertimbang) ---
    if sum(w) == 0:
        hasil = 0
    else:
        hasil = sum(np.array(w) * np.array(z)) / sum(w)

    # --- Output ---
    st.subheader("🔍 Hasil Perhitungan")
    st.write(f"**Tingkat Kepuasan Pelanggan = {hasil:.2f}%**")


    # --- Detail perhitungan ---
    with st.expander("📊 Lihat Detail Perhitungan Lengkap"):
        # --- Visualisasi Fungsi Keanggotaan ---
        st.markdown("### Visualisasi Fungsi Keanggotaan")

        x = np.linspace(0, 100, 200)

        # Fungsi keanggotaan kualitas
        y_kualitas_buruk = [trapezoid_left(i, 0, 50) for i in x]
        y_kualitas_cukup = [triangle(i, 40, 55, 70) for i in x]
        y_kualitas_baik = [trapezoid_right(i, 60, 100) for i in x]

        col1, col2 = st.columns(2)

        with col1:
            fig1, ax1 = plt.subplots()
            ax1.plot(x, y_kualitas_buruk, label="Buruk")
            ax1.plot(x, y_kualitas_cukup, label="Cukup")
            ax1.plot(x, y_kualitas_baik, label="Baik")
            ax1.axvline(kualitas, color='red', linestyle='--', label=f"Input: {kualitas}")
            ax1.set_title("Fungsi Keanggotaan - Kualitas Produk")
            ax1.set_xlabel("Nilai Kualitas")
            ax1.set_ylabel("Derajat Keanggotaan (μ)")
            ax1.legend()
            st.pyplot(fig1, use_container_width=True)

        # Fungsi keanggotaan harga
        y_harga_murah = [trapezoid_left(i, 0, 30) for i in x]
        y_harga_terjangkau = [triangle(i, 20, 40, 60) for i in x]
        y_harga_mahal = [trapezoid_right(i, 50, 100) for i in x]

        with col2:
            fig2, ax2 = plt.subplots()
            ax2.plot(x, y_harga_murah, label="Murah")
            ax2.plot(x, y_harga_terjangkau, label="Terjangkau")
            ax2.plot(x, y_harga_mahal, label="Mahal")
            ax2.axvline(harga, color='red', linestyle='--', label=f"Input: {harga}")
            ax2.set_title("Fungsi Keanggotaan - Harga Produk")
            ax2.set_xlabel("Nilai Harga")
            ax2.set_ylabel("Derajat Keanggotaan (μ)")
            ax2.legend()
            st.pyplot(fig2, use_container_width=True)
            
        st.markdown("### 1. Fuzzifikasi")
        st.write(f"Nilai input yang diberikan:")
        st.write(f"- **Kualitas Produk:** {kualitas}")
        st.write(f"- **Harga Produk:** {harga}")

        st.markdown("**a. Derajat Keanggotaan Kualitas Produk:**")
        st.table([
            {"Kategori": "Buruk", "μ": round(μ_kualitas["buruk"], 3)},
            {"Kategori": "Cukup", "μ": round(μ_kualitas["cukup"], 3)},
            {"Kategori": "Baik", "μ": round(μ_kualitas["baik"], 3)}
        ])

        st.markdown("**b. Derajat Keanggotaan Harga Produk:**")
        st.table([
            {"Kategori": "Murah", "μ": round(μ_harga["murah"], 3)},
            {"Kategori": "Terjangkau", "μ": round(μ_harga["terjangkau"], 3)},
            {"Kategori": "Mahal", "μ": round(μ_harga["mahal"], 3)}
        ])

        st.markdown("---")
        st.markdown("### 2. Inferensi (Penerapan Aturan Sugeno)")
        st.write("""
        Pada tahap ini, setiap aturan dihitung berdasarkan **operator MIN** 
        untuk mendapatkan bobot keanggotaan terkecil dari dua kondisi (kualitas & harga).
        """)
        st.dataframe(detail_inferensi, use_container_width=True)

        st.markdown("---")
        st.markdown("### 3. Defuzzifikasi (Perhitungan Nilai Akhir)")
        st.latex(r"y = \frac{\sum (w_i \times z_i)}{\sum w_i}")

        st.write(f"""
        Perhitungan:
        - Jumlah w×z (Σwz) = **{sum(np.array(w)*np.array(z)):.3f}**
        - Jumlah bobot (Σw) = **{sum(w):.3f}**
        """)
        st.success(f"Hasil Defuzzifikasi = {hasil:.2f}%")

    st.markdown("---")
    st.caption("© 2025 - Website Soft Computing | Dibuat dengan menggunakan Streamlit")
