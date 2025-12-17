import streamlit as st
import importlib

st.set_page_config(page_title="Tugas Mingguan Soft Computing", layout="wide")

st.markdown(
    """
    <style>
        .navbar {
            display: flex;
            justify-content: center;
            gap: 10px;
            background-color: gray;
            padding: 10px;
            border-radius: 10px;
            margin-bottom: 20px;
        }
        .nav-item {
            text-decoration: none !important;
            color: white !important;
            font-weight: 600;
            padding: 5px 15px;
            border-radius: 10px;
            transition: all 0.3s ease;
        }
        .nav-item:hover {
            transition: all 0.3s ease;
            background-color: white;
            color: black !important;
            font-size: 18px;
        }
    </style>
    """,
    unsafe_allow_html=True
)

halaman_list = {
    "Homepage": "homepage",
    "Tugas 1: Soft Computing, Logika Fuzzy, & Jaringan Syaraf Tiruan": "SoftComputingTugas1",
    "Tugas 2: Studi Kasus Logika Fuzzy Metode Sugeno": "SoftComputingTugas2",
    "Tugas 3: Simulasi Algoritma Genetika Knapsack Problem": "SoftComputingTugas3",
    "Tugas 4: Simulasi Algoritma Genetika Travelling Salesman Problem": "SoftComputingTugas4"
}

query_params = st.query_params
halaman_aktif = query_params.get("page", "homepage")

nav_html = '<div class="navbar">'
for nama, modul in halaman_list.items():
    aktif = "active" if halaman_aktif == modul else ""
    nav_html += f'<a class="nav-item {aktif}" href="?page={modul}" target="_self">{nama}</a>'
nav_html += "</div>"
st.markdown(nav_html, unsafe_allow_html=True)

def jalankan_halaman(nama_modul: str):
    try:
        modul = importlib.import_module(nama_modul)
        if hasattr(modul, "run"):
            modul.run()
        else:
            st.error(f"Modul `{nama_modul}` tidak memiliki fungsi `run()`")
    except ModuleNotFoundError:
        st.warning(f"Halaman `{nama_modul}` belum dibuat")
    except Exception as e:
        st.error(f"Terjadi kesalahan saat membuka halaman: {e}")

if halaman_aktif == "homepage":
    st.title("Website Tugas Mingguan Soft Computing")
    st.subheader("👋 Selamat Datang!")

    st.markdown("---")
    with st.expander("Identitas Mahasiswa"):
        st.write("""
            **Nama:** M. Rahmat Effendi\n 
            **NIM:** 2311016210018\n
            **Mata Kuliah:** Soft Computing\n  
            **Dosen Pengampu:** Andi Farmadi, M.T.
        """)
    
    st.markdown("---")
    st.write("""
        Ini adalah website untuk mata kuliah **Soft Computing** yang dibuat menggunakan **Streamlit**.
        Website ini berisi kumpulan tugas mingguan yang membahas berbagai topik seperti:
        - Logika Fuzzy
        - Jaringan Saraf Tiruan
        - Algoritma Genetika
        - dan topik Soft Computing lainnya
    """)

    st.markdown("---")
    st.caption("© 2025 - Website Soft Computing | Dibuat dengan menggunakan Streamlit")
else:
    jalankan_halaman(halaman_aktif)