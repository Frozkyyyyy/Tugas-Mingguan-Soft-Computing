import streamlit as st

def run():
    st.sidebar.title("Navigasi Modul")
    pilihan = st.sidebar.radio("Pilih bagian:", (
        "Bagian 1: Soft Computing",
        "Bagian 2.1: Logika Fuzzy",
        "Bagian 2.2: Fuzzy Inference System (FIS)",
        "Bagian 3: Jaringan Syaraf Tiruan (JST)",
    ))

    st.title("Modul: Soft Computing, Logika Fuzzy, Neural Network")
    st.write("---")

    if pilihan == "Bagian 1: Soft Computing":
        st.header("BAGIAN 1: SOFT COMPUTING")

        st.subheader("1.1 Definisi dan Metodologi")
        st.markdown(
            "Soft Computing merupakan cabang dari kecerdasan buatan yang menekankan kemampuan sistem untuk menangani ketidakpastian, aproksimasi, dan ambiguitas."
            "Metodologinya tidak mengandalkan logika kaku (hard computing), tetapi menggunakan mekanisme yang lebih alami seperti adaptasi, pembelajaran, dan heuristik."
            "Dalam praktiknya, soft computing sering memadukan beberapa teknik (fuzzy, neural networks, evolutionary algorithms) sehingga solusi yang dihasilkan tidak harus matematis sempurna, tetapi efektif dan robust di lingkungan nyata."
        )

        st.subheader("1.2 Hubungan antara Logika Fuzzy, JST, dan Evolutionary Computing")
        st.markdown(
            "Ketiga elemen utama Soft Computing memiliki peran yang saling melengkapi: "
            "- **Logika Fuzzy** menangani ketidakpastian dan memungkinkan representasi pengetahuan pakar dalam bentuk aturan berbasis bahasa (IF-THEN)."
            "- **Jaringan Syaraf Tiruan (JST)** mempelajari pola dari data dan mampu melakukan generalisasi dari contoh."
            "- **Evolutionary Computing** (mis. Genetic Algorithms) digunakan untuk optimisasi — seperti penentuan struktur atau parameter terbaik (mis. bobot, bentuk fungsi keanggotaan, atau aturan fuzzy)."
            "Secara praktis, kita sering melihat arsitektur hibrida: fuzzy+NN (neuro-fuzzy) untuk menggabungkan kemampuan representasi aturan dan kemampuan belajar, serta evolutionary untuk menyempurnakan parameter otomatis."
        )

        st.subheader("1.3 Aplikasi Terintegrasi Soft Computing")
        st.markdown("""
            "Contoh aplikasi terintegrasi antara lain: "
            "- **Pengendalian proses industri**: fuzzy untuk kebijakan kontrol, NN untuk estimasi parameter sistem, GA untuk tuning.
            
    - **Prediksi dan peramalan**: NN mempelajari pola historis, fuzzy menangani ketidakpastian input, evolutionary mengoptimalkan arsitektur.
            
    - **Sistem keputusan medis**: aturan fuzzy mewakili pengetahuan dokter, NN membantu klasifikasi citra medis, GA digunakan untuk seleksi fitur.
            
    - **Kendaraan otonom**: gabungan sensor, aturan fuzzy untuk pengambilan keputusan berbasis linguistik, dan NN untuk deteksi objek.
        """)

    elif pilihan == "Bagian 2.1: Logika Fuzzy":
        st.header("BAGIAN 2.1: LOGIKA FUZZY")

        st.subheader("2.1.1 Pendahuluan Logika Fuzzy")
        st.markdown(
            "Logika Fuzzy diperkenalkan oleh Lotfi Zadeh pada tahun 1965 sebagai cara memodelkan ketidakpastian linguistik. Ide intinya adalah memperbolehkan nilai kebenaran kontinu pada rentang [0,1], bukan hanya 0 atau 1. Ini memungkinkan representasi konsep seperti 'cukup panas' atau 'agak lembab'—yang sulit dimodelkan dengan logika biner tradisional."
        )

        st.subheader("2.1.2 Definisi dan Konsep Dasar")
        st.markdown(
            "Himpunan fuzzy (fuzzy set) didefinisikan melalui fungsi keanggotaan μ_A(x) yang memberikan nilai antara 0 dan 1 untuk setiap elemen x. Nilai ini menunjukkan 'derajat' keanggotaan x dalam himpunan A. Konsep penting lain: universe of discourse (ruang nilai yang mungkin), linguistic variable (variabel yang direpresentasikan dengan label linguistik), dan fuzzy rule (aturan IF-THEN yang menggunakan label tersebut)."
        )

        st.subheader("2.1.3 Alasan Penggunaan Logika Fuzzy")
        st.markdown("""
            "Beberapa alasan utama menggunakan logika fuzzy:
            
    - **Human readable**: aturan fuzzy dapat ditulis dalam bahasa alami, memudahkan integrasi pengetahuan pakar.
            
    - **Toleransi terhadap noise**: sistem fuzzy tidak sensitif terhadap variasi kecil pada input.
            
    - **Implementasi sederhana**: untuk banyak aplikasi kontrol, sistem fuzzy lebih mudah dirancang daripada model matematis lengkap.
            
    - **Fleksibilitas**: bentuk fungsi keanggotaan dan aturan dapat disesuaikan untuk kebutuhan spesifik."
        """)

        st.subheader("2.1.4 Aplikasi Logika Fuzzy")
        st.markdown(
            "Aplikasi praktis mencakup: pengontrol AC otomatis (mengatur kecepatan kipas berdasarkan derajat kenyamanan), sistem pengereman ABS, pengendalian mesin cuci (menentukan durasi pencucian), serta sistem penilaian kelayakan kredit (menggabungkan variabel ekonomi yang tidak pasti). Di luar industri, fuzzy juga dipakai di aplikasi multimedia, rekomendasi, dan diagnosa."
        )

        st.subheader("2.1.5 Perbandingan Logika Fuzzy dan Logika Crisp")
        st.markdown("""
            "Perbandingan singkat:
            
    - **Logika Crisp:** Keputusan tegas (0 atau 1). Cocok bila model eksak tersedia.
            
    - **Logika Fuzzy:** Keputusan bertingkat. Cocok bila fenomena bersifat subjektif atau tidak dapat dimodelkan secara presisi.
            
    Karena itu, fuzzy sering dipilih untuk masalah yang lebih bergantung pada intuisi dan aturan pakar."
        """)

        st.subheader("2.1.6 Himpunan Fuzzy")
        st.markdown(
            "Contoh: Definisikan variabel 'suhu' pada rentang 0-50°C. Himpunan fuzzy: 'dingin', 'sejuk', 'normal', 'hangat', 'panas'. Setiap label memiliki fungsi keanggotaan yang memberi nilai derajat keanggotaan untuk setiap suhu tertentu. Hal ini memungkinkan overlapping (tumpang tindih) antara label, mis. suhu 25°C bisa memiliki derajat 0.2 pada 'sejuk' dan 0.8 pada 'normal'."
        )

        st.subheader("2.1.7 Fungsi Keanggotaan")
        st.markdown(
            "Fungsi keanggotaan menentukan bagaimana nilai numerik dipetakan ke derajat keanggotaan. Pemilihan bentuk fungsi dipengaruhi oleh kebutuhan interpretasi dan kemudahan komputasi. Berikut penjelasan tiap bentuk:")

        st.markdown("**a. Fungsi Linier** — Deskripsi:** Fungsi naik/turun linear (ramp) mentransformasikan nilai input secara bertahap. Berguna untuk batasan sederhana antara dua region.")
        st.markdown("**b. Fungsi Segitiga** — Deskripsi:** Mempunyai titik puncak tunggal; lazim dipakai karena sederhana dan komputasi ringan. Parameter: a (awal), b (puncak), c (akhir).")
        st.markdown("**c. Fungsi Trapesium** — Deskripsi:** Memiliki plateau sehingga ada rentang nilai dengan keanggotaan penuh (1). Parameter: a, b, c, d.")
        st.markdown("**d. Bentuk Bahu (Shoulder)** — Deskripsi:** Menangani nilai ekstrem; contohnya fungsi yang bernilai 1 pada seluruh rentang rendah hingga titik tertentu, lalu turun ke 0.")
        st.markdown("**e. Bentuk Kurva-S (Sigmoid)** — Deskripsi:** Memberikan transisi halus antara 0 dan 1; parametriknya mengatur kemiringan dan titik tengah. Berguna bila perubahan harus lembut.")
        st.markdown("**f. Bentuk Lonceng (Bell Curve)** — Deskripsi:** Simetris dan menyerupai distribusi normal; cocok untuk representasi konsep dengan pusat dan penyebaran tertentu.")

        st.subheader("2.1.8 Operasi pada Himpunan Fuzzy")
        st.markdown("""
            "Operasi dasar:
            
    - **Union (OR):** derajat keanggotaan hasil = max(μ_A(x), μ_B(x)).
            
    - **Intersection (AND):** derajat keanggotaan hasil = min(μ_A(x), μ_B(x)).
            
    - **Complement (NOT):** μ_notA(x) = 1 - μ_A(x).
            
    Terdapat juga operator lain (algebraic sum/product, bounded sum/product) yang dipilih sesuai konteks aplikasi."
        """)

        st.subheader("2.1.9 Kaidah Fuzzy (Fuzzy Rules)")
        st.markdown("""
            "Aturan fuzzy disusun mengikuti pola IF antecedent THEN consequent. Contoh lebih kompleks:
            
    IF (suhu IS PANAS) AND (kelembapan IS TINGGI) THEN (kipas IS CEPAT).
            
    Setiap antecedent dievaluasi menghasilkan nilai kebenaran; nilai ini digunakan untuk menentukan kontribusi aturan terhadap output melalui operator impliciation. Aturan dapat diberi bobot untuk menandakan kepentingannya."
        """)

        st.subheader("2.1.10 Sistem Inferensi Fuzzy")
        st.markdown("""
            "Tahapan utama sistem inferensi:
            
    1. **Fuzzifikasi:** mengubah input numerik menjadi derajat keanggotaan pada himpunan fuzzy.
            
    2. **Evaluasi aturan:** menerapkan operator logika fuzzy (AND/OR) pada antecedent untuk mendapatkan firing strength setiap aturan.
            
    3. **Impliciation dan agregasi:** menentukan himpunan output sementara tiap aturan dan menggabungkannya.
            
    4. **Defuzzifikasi:** mengubah himpunan output gabungan menjadi nilai numerik tunggal (metode populer: centroid, bisector, mean of maxima, dll.).
            
    Penjelasan praktis: fuzzifikasi dan defuzzifikasi adalah jembatan antara dunia numerik dan dunia linguistik."
        """)

        st.subheader("2.1.11 Contoh Ilustrasi dan Tabel")
        st.markdown(
            "Contoh singkat: Sistem pengatur suhu dengan input: suhu (°C) dan kelembapan (%). Himpunan suhu: 'dingin','normal','panas'. Himpunan kelembapan: 'rendah','sedang','tinggi'. Buat tabel fungsi keanggotaan untuk setiap himpunan, lalu susun aturan: IF suhu IS PANAS AND kelembapan IS TINGGI THEN kipas IS CEPAT. Lihat langkah perhitungan fuzzifikasi -> firing strength -> agregasi -> defuzzifikasi (centroid) untuk mendapatkan kecepatan kipas akhir."
        )

    elif pilihan == "Bagian 2.2: Fuzzy Inference System (FIS)":
        st.header("BAGIAN 2.2: FUZZY INFERENCE SYSTEM (FIS)")

        st.subheader("2.2.1 Pendahuluan FIS")
        st.markdown(
            "Fuzzy Inference System (FIS) adalah kerangka kerja untuk menerapkan logika fuzzy ke dalam sistem keputusan. FIS menggabungkan fungsi keanggotaan, aturan fuzzy, dan metode defuzzifikasi untuk mengubah input numerik menjadi output yang bermakna (baik berupa label linguistik maupun nilai numerik)."
        )

        st.subheader("2.2.2 Metode-Metode FIS")
        st.markdown("Secara umum ada tiga metode FIS yang populer: Mamdani, Sugeno, dan Tsukamoto. Masing-masing berbeda dalam cara mereka menghasilkan dan mengagregasi output.")

        st.markdown("**a. Metode Mamdani**")
        st.markdown("""
            "Mamdani adalah metode paling intuitif dan banyak dipakai di kontrol industri. Pada Mamdani, consequent dari aturan adalah himpunan fuzzy. Setelah evaluasi aturan dan agregasi, himpunan output dikombinasikan dan kemudian di-defuzzify (mis. centroid) untuk mendapatkan nilai numerik.
            
    Kelebihan: mudah dipahami dan merepresentasikan pengetahuan pakar secara langsung.
            
    Kekurangan: komputasi defuzzifikasi bisa mahal jika aturan banyak."
        """)

        st.markdown("**b. Metode Sugeno**")
        st.markdown(
            "Sugeno menggantikan himpunan fuzzy pada consequent dengan fungsi linear (atau konstanta). Output akhir dihitung sebagai rata-rata berbobot dari nilai-nilai fungsi consequent. Sugeno lebih efisien secara komputasi dan cocok untuk integrasi dengan metode optimisasi dan kontrol adaptif."
        )

        st.markdown("**c. Metode Tsukamoto**")
        st.markdown(
            "Pada metode Tsukamoto, setiap aturan menghasilkan suatu nilai numerik tunggal melalui fungsi monotonic pada consequent. Kontribusi aturan digabungkan dengan cara rata-rata berbobot. Tsukamoto cocok untuk masalah di mana consequent harus monoton terhadap variabel input."
        )

        st.subheader("2.2.3 Studi Kasus: Prediksi Jumlah Produksi Barang")
        st.markdown("""
            "Studi kasus ini menggambarkan langkah penerapan FIS sederhana:
            
    **a. Fuzzifikasi:** Tentukan variabel input, misal 'stok' dan 'permintaan'. Buat himpunan fuzzy untuk masing-masing (stok: rendah/sedang/tinggi; permintaan: rendah/tinggi). Terjemahkan nilai numerik menjadi derajat keanggotaan.
            
    **b. Inferensi:** Susun aturan, misal: IF stok IS RENDAH AND permintaan IS TINGGI THEN produksi IS TINGGI. Evaluasi semua aturan untuk menentukan firing strength.
            
    **c. Defuzzifikasi:** Gabungkan himpunan output sementara dan gunakan metode centroid untuk mendapatkan nilai produksi akhir dalam satuan unit barang.
            
    Langkah ini bisa diimplementasikan menggunakan tool seperti scikit-fuzzy di Python atau toolbox fuzzy di Matlab."
        """)

        st.subheader("2.2.4 Studi Kasus: Pemberian Beasiswa")
        st.markdown("""
            "Contoh variabel: IPK, penghasilan orang tua, dan prestasi non-akademik. Buat himpunan fuzzy untuk setiap variabel (mis. IPK: rendah/sedang/tinggi). Susun aturan yang mencerminkan kebijakan beasiswa, misalnya: IF IPK IS TINGGI AND penghasilan IS RENDAH THEN kelayakan IS TINGGI.
            
    Evaluasi sistem menghasilkan nilai kelayakan antara 0-1, kemudian tentukan ambang untuk rekomendasi (mis. >=0.7 => layak)."
        """)

    elif pilihan == "Bagian 3: Jaringan Syaraf Tiruan (JST)":
        st.header("BAGIAN 3: JARINGAN SYARAF TIRUAN (JST)")

        st.subheader("3.1 Pendahuluan JST")
        st.markdown(
            "Jaringan Syaraf Tiruan (JST) adalah model komputasi yang terinspirasi dari jaringan neuron biologis. JST digunakan untuk mempelajari pola dan hubungan non-linear dari data. Mereka menjadi pondasi banyak aplikasi modern seperti pengenalan citra, pemrosesan bahasa alami, dan sistem rekomendasi."
        )

        st.subheader("3.2 Sel Syaraf Biologis dan Tiruan")
        st.markdown("""
            "Neuron biologis menerima sinyal lewat dendrit, mengolahnya di soma, lalu menghasilkan sinyal keluar di akson. Neuron tiruan menyederhanakan proses ini: input dikalikan bobot, dijumlahkan, lalu dilewatkan ke fungsi aktivasi untuk menghasilkan output.
            
    Komponen utama: input vector, bobot (weights), bias, fungsi aktivasi, dan output."
        """)

        st.subheader("3.3 Model Struktur Neuron JST")
        st.markdown(
            "Model matematika sederhana neuronnya: output = f(Σ(w_i * x_i) + b). Di sini f adalah fungsi aktivasi, w_i adalah bobot, x_i adalah input, dan b adalah bias. Pelatihan jaringan bertujuan menemukan bobot dan bias yang meminimalkan kesalahan pada data pelatihan."
        )

        st.subheader("3.4 Fungsi Aktivasi")
        st.markdown("Fungsi aktivasi memperkenalkan non-linearitas sehingga jaringan dapat mempelajari hubungan kompleks. Berikut fungsi yang umum digunakan:")
        st.markdown("**3.4.1 Fungsi Undak Biner (Step)** — Output 0 atau 1 berdasarkan ambang; simpel tapi tidak cocok untuk pembelajaran berbasis gradien.")
        st.markdown("**3.4.2 Fungsi Bipolar** — Menghasilkan output -1 atau 1; digunakan di beberapa jaringan klasik.")
        st.markdown("**3.4.3 Fungsi Linier** — Output proporsional dengan input; berguna di layer output untuk masalah regresi.")
        st.markdown("**3.4.4 Fungsi Sigmoid** — Output pada rentang (0,1); halus dan berbedaable; sering dipakai pada arsitektur lama, namun rentan pada masalah vanishing gradient jika jaringan dalam.")

        st.subheader("3.5 Arsitektur JST")
        st.markdown("""
            "Tipe arsitektur umum:
            
    **3.5.1 Single Layer Net:** hanya satu layer bobot (perceptron). Dapat memecahkan masalah linear separable.
            
    **3.5.2 Multilayer Net (MLP):** memiliki satu atau lebih lapisan tersembunyi; mampu memodelkan fungsi non-linear kompleks.
            
    **3.5.3 Competitive Net:** neuron bersaing untuk aktivasi; digunakan pada clustering dan pengenalan pola (mis. Kohonen SOM)."
        """)

        st.subheader("3.6 Proses Pembelajaran Jaringan")
        st.markdown("""
            "Jenis pembelajaran utama:
            
    **3.6.1 Pembelajaran Terawasi (Supervised):** model dilatih menggunakan pasangan input-output (label). Contoh algoritma: perceptron, backpropagation untuk MLP.
            
    **3.6.2 Pembelajaran Tak Terawasi (Unsupervised):** model menemukan struktur data tanpa label; contoh: clustering, SOM.
            
    **3.6.3 Hybrid:** gabungan fuzzy+NN atau penggunaan evolutionary untuk optimisasi. Hybrid sering dipakai untuk mendapatkan sistem yang lebih interpretable sekaligus adaptif."
        """)

        st.subheader("3.7 Model Neuron")
        st.markdown("""
            "Beberapa model neuron klasik:
            
    **3.7.1 Neuron McCulloch-Pitts:** model awal yang menghasilkan output biner berdasarkan kombinasi logika.
            
    **3.7.2 Neuron Hebb:** prinsip belajar Hebbian ("neurons that fire together wire together"); bobot diperbarui berdasarkan korelasi input-output.
            
    **3.7.3 Perceptron:** unit linear dengan aturan pembaruan bobot untuk masalah klasifikasi linear separable.
            
    **3.7.4 Adaline dan Madaline:** Adaline menggunakan fungsi aktivasi linear dan pembelajaran berdasarkan minimum mean squared error; Madaline merupakan jaringan multiple Adaline.
            
    **3.7.5 Back Propagation:** algoritma utama untuk melatih MLP dengan menghitung gradien loss terhadap bobot menggunakan chain rule, lalu memperbarui bobot dengan gradient descent."
        """)
    
    st.markdown("---")    
    st.caption("© 2025 - Website Soft Computing | Dibuat dengan menggunakan Streamlit")