import random
import streamlit as st
import pandas as pd

# ---------------------------------------------------------
# 1. Fungsi bantu
# ---------------------------------------------------------
def decode(chromosome, item_list, items):
    # Kembalikan list item, total berat, total nilai
    total_weight = 0
    total_value = 0
    chosen_items = []
    for gene, name in zip(chromosome, item_list):
        if gene == 1:
            total_weight += items[name]['weight']
            total_value += items[name]['value']
            chosen_items.append(name)
    return chosen_items, total_weight, total_value

def fitness(chromosome, capacity, item_list, items):
    # Fungsi fitness dengan penalti berat
    _, total_weight, total_value = decode(chromosome, item_list, items)
    if total_weight <= capacity:
        return total_value
    else:
        # Penalti berat berlebih
        return 0

def roulette_selection(population, fitnesses):
    # Seleksi roulette wheel
    total_fit = sum(fitnesses)
    if total_fit == 0:
        # Jika semua fitness nol, pilih acak
        return random.choice(population)
    pick = random.uniform(0, total_fit)
    current = 0
    for chrom, fit in zip(population, fitnesses):
        current += fit
        if current >= pick:
            return chrom
    return population[-1]

def crossover(p1, p2):
    # Single-point crossover
    if len(p1) != len(p2):
        raise ValueError("Parent length mismatch")
    point = random.randint(1, len(p1) - 1)
    child1 = p1[:point] + p2[point:]
    child2 = p2[:point] + p1[point:]
    return child1, child2

def mutate(chromosome, mutation_rate=0.1):
    # Flip bit dengan probabilitas mutation_rate
    return [1 - g if random.random() < mutation_rate else g for g in chromosome]

# ---------------------------------------------------------
# 2. Algoritma Genetika
# ---------------------------------------------------------
def genetic_algorithm(items, capacity, pop_size, generations, crossover_rate, mutation_rate, elitism):
    item_list = list(items.keys())
    n_items = len(item_list)
    # Inisialisasi populasi acak (0/1)
    population = [[random.randint(0, 1) for _ in range(n_items)] for _ in range(pop_size)]
    history = []

    for gen in range(generations):
        # Hitung fitness
        fitnesses = [fitness(ch, capacity, item_list, items) for ch in population]
        # Catat individu terbaik
        best_index = fitnesses.index(max(fitnesses))
        best_chrom = population[best_index]
        best_items, w, v = decode(best_chrom, item_list, items)

        history.append({
            'Generasi': gen + 1,
            'Kromosom': str(best_chrom),
            'Item': ", ".join(best_items),
            'Berat': w,
            'Nilai': v,
            'Fitness': fitness(best_chrom, capacity, item_list, items)
        })

        # Buat generasi baru
        new_population = []
        # Elitism: pertahankan individu terbaik
        if elitism:
            new_population.append(best_chrom)
        # Reproduksi
        while len(new_population) < pop_size:
            # Seleksi orang tua
            parent1 = roulette_selection(population, fitnesses)
            parent2 = roulette_selection(population, fitnesses)
            # Crossover
            if random.random() < crossover_rate:
                child1, child2 = crossover(parent1, parent2)
            else:
                child1, child2 = parent1[:], parent2[:]
            # Mutasi
            child1 = mutate(child1, mutation_rate)
            child2 = mutate(child2, mutation_rate)
            # Tambah ke populasi baru
            new_population.extend([child1, child2])
        # BAtasi ukuran populasi
        population = new_population[:pop_size]
    # Ambil hasil akhir
    fitnesses = [fitness(ch, capacity, item_list, items) for ch in population]
    best_index = fitnesses.index(max(fitnesses))
    best_chrom = population[best_index]
    best_items, w, v = decode(best_chrom, item_list, items)

    hasil = {
        'Kromosom Terbaik': best_chrom,
        'Item Terpilih': best_items,
        'Total Berat': w,
        'Total Nilai': v,
        'Fitness Akhir': fitness(best_chrom, capacity, item_list, items)
    }
    return hasil, pd.DataFrame(history)

# ---------------------------------------------------------
# 3. Antarmuka Streamlit
# ---------------------------------------------------------
def run():
    st.title("🎒 Simulasi Algoritma Genetika untuk Knapsack Problem")
    st.write("---")

    st.markdown("### Masukkan Data Item")
    jumlah_item = st.number_input("Jumlah item", min_value=1, max_value=10, value=4, step=1)

    # Input data item
    items = {}
    for i in range(jumlah_item):
        with st.expander(f"Item {i+1}"):
            nama = st.text_input(f"Nama Item {i+1}", value=chr(65 + i))  # A, B, C, ...
            berat = st.number_input(f"Berat {nama}", min_value=1, max_value=100, value=(i+1)*2, step=1)
            nilai = st.number_input(f"Nilai {nama}", min_value=1, max_value=100, value=(i+1)*3, step=1)
            items[nama] = {'weight': berat, 'value': nilai}

    capacity = st.number_input("Kapasitas tas (capacity)", min_value=1, max_value=200, value=15)

    st.divider()

    st.markdown("### Parameter Algoritma Genetika")
    col1, col2 = st.columns(2)
    with col1:
        pop_size = st.number_input("Ukuran Populasi", min_value=4, max_value=100, value=8, step=1)
        generations = st.number_input("Jumlah Generasi", min_value=1, max_value=100, value=8, step=1)
    with col2:
        crossover_rate = st.slider("Crossover Rate", 0.0, 1.0, 0.8, 0.05)
        mutation_rate = st.slider("Mutation Rate", 0.0, 1.0, 0.1, 0.05)

    elitism = st.checkbox("Gunakan Elitism", value=True)

    # ---------------------------------------------------------
    # 4. Jalankan Algoritma
    # ---------------------------------------------------------
    if st.button("Jalankan Algoritma"):
        random.seed(42)
        hasil, history = genetic_algorithm(items, capacity, pop_size, generations, crossover_rate, mutation_rate, elitism)

        st.subheader("Hasil per Generasi")
        st.dataframe(history, use_container_width=True)

        # Tampilkan hasil akhir
        st.subheader("Hasil Akhir")
        st.markdown(f"""
        **Kromosom terbaik:** {hasil['Kromosom Terbaik']}  
        **Item terpilih:** {hasil['Item Terpilih']}  
        **Total berat:** {hasil['Total Berat']}  
        **Total nilai:** {hasil['Total Nilai']}  
        **Fitness akhir:** {hasil['Fitness Akhir']}
        """)
        
        # Visualisasi perkembangan fitness
        st.line_chart(history.set_index("Generasi")["Fitness"], height=250, use_container_width=True)

        st.success(f"Kromosom terbaik menghasilkan nilai total {hasil['Total Nilai']} dengan berat {hasil['Total Berat']} dari kapasitas {capacity}.")

    st.markdown("---")
    st.caption("© 2025 - Website Soft Computing | Dibuat dengan menggunakan Streamlit")
