import streamlit as st
import pandas as pd
import numpy as np
import random
import matplotlib.pyplot as plt

# ------------------------------------------------
# 1. Konfigurasi Tampilan
# ------------------------------------------------
def run():
    st.title("Simulasi Algoritma Genetika untuk Travelling Salesman Problem")
    st.write("---")

    # ------------------------------------------------
    # 2. Input Jumlah Kota
    # ------------------------------------------------
    st.header("1. Masukkan Jumlah Kota")
    num_cities = st.number_input("Jumlah Kota", min_value=3, max_value=50, value=5)

    # Membuat nama kota default: City 1, City 2, ...
    city_names = [f"City {i+1}" for i in range(num_cities)]

    # ------------------------------------------------
    # 3. Input Matriks Jarak Langsung
    # ------------------------------------------------
    st.header("2. Masukkan Matriks Jarak")

    # Matriks awal (nilai default 0)
    default_matrix = pd.DataFrame(
        np.zeros((num_cities, num_cities)),
        columns=city_names,
        index=city_names
    )

    st.markdown("Isi tabel berikut dengan jarak antar kota:")

    edited_matrix = st.data_editor(default_matrix, num_rows="dynamic")

    # Cek apakah matriks valid
    if edited_matrix.isnull().values.any():
        st.warning("Pastikan tidak ada nilai kosong pada matriks")
    else:
        dist_matrix = edited_matrix.values.astype(float)
        cities = list(edited_matrix.index)

        # ------------------------------------------------
        # 4. Parameter GA
        # ------------------------------------------------
        st.header("3. Pengaturan Parameter GA")

        col1, col2, col3 = st.columns(3)
        with col1:
            POP_SIZE = st.number_input("Ukuran Populasi", 50, 1000, 250)
            GENERATIONS = st.number_input("Jumlah Generasi", 50, 2000, 300)

        with col2:
            PC = st.slider("Probabilitas Crossover", 0.0, 1.0, 0.8)
            PM = st.slider("Probabilitas Mutasi", 0.0, 1.0, 0.2)

        with col3:
            TOURNAMENT_K = st.number_input("Tournament Size", 2, 20, 5)
            ELITE_SIZE = st.number_input("Jumlah Elite", 1, 10, 1)

        # ------------------------------------------------
        # 5. Algoritma Genetika
        # ------------------------------------------------

        def route_distance(route):
            return sum(dist_matrix[route[i], route[(i+1)%len(route)]] for i in range(len(route)))

        def create_individual(n):
            ind = list(range(n))
            random.shuffle(ind)
            return ind

        def initial_population(size, n):
            return [create_individual(n) for _ in range(size)]

        def tournament_selection(pop):
            k = random.sample(pop, TOURNAMENT_K)
            return min(k, key=lambda ind: route_distance(ind))

        def ordered_crossover(p1, p2):
            a, b = sorted(random.sample(range(len(p1)), 2))
            child = [-1] * len(p1)
            child[a:b+1] = p1[a:b+1]

            p2_idx = 0
            for i in range(len(p1)):
                if child[i] == -1:
                    while p2[p2_idx] in child:
                        p2_idx += 1
                    child[i] = p2[p2_idx]
            return child

        def swap_mutation(ind):
            a, b = random.sample(range(len(ind)), 2)
            ind[a], ind[b] = ind[b], ind[a]

        # ------------------------------------------------
        # 6. Jalankan GA
        # ------------------------------------------------

        if st.button("Jalankan Genetic Algorithm"):
            pop = initial_population(POP_SIZE, len(cities))
            best = min(pop, key=lambda ind: route_distance(ind))
            best_dist = route_distance(best)

            history = []
            progress = st.progress(0)
            status = st.empty()

            for g in range(GENERATIONS):
                pop = sorted(pop, key=lambda ind: route_distance(ind))

                if route_distance(pop[0]) < best_dist:
                    best = pop[0]
                    best_dist = route_distance(best)

                new_pop = []
                new_pop.extend(pop[:ELITE_SIZE])

                while len(new_pop) < POP_SIZE:
                    p1 = tournament_selection(pop)
                    p2 = tournament_selection(pop)

                    child = ordered_crossover(p1, p2) if random.random() < PC else p1[:]
                    if random.random() < PM:
                        swap_mutation(child)

                    new_pop.append(child)

                pop = new_pop
                history.append(best_dist)

                progress.progress((g+1)/GENERATIONS)
                status.text(f"Generasi {g+1} / {GENERATIONS}  |  Jarak terbaik: {best_dist:.4f}")

            # ------------------------------------------------
            # 7. Output Hasil
            # ------------------------------------------------
            st.header("4. Hasil Optimal")

            best_route = [cities[i] for i in best]

            st.subheader("Rute Terbaik")
            st.write(" → ".join(best_route + [best_route[0]]))

            st.subheader("Jarak Total")
            st.write(f"{best_dist:.4f}")

            # Grafik Konvergensi
            st.subheader("Grafik Konvergensi")
            fig, ax = plt.subplots(figsize=(8,3))
            ax.plot(history, linewidth=2)
            ax.set_xlabel("Generasi")
            ax.set_ylabel("Jarak Terbaik")
            ax.grid(True, linestyle="--", alpha=0.5)
            st.pyplot(fig)

            # Simpan hasil ke CSV
            hasil_df = pd.DataFrame({"Rute": best_route})
            st.download_button(
                "Download Hasil (CSV)", 
                data=hasil_df.to_csv(index=False), 
                file_name="hasil_TSP_GA.csv"
            )
