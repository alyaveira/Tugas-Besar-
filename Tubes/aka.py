import time
import matplotlib.pyplot as plt
from prettytable import PrettyTable

# Rekursif
def huruf_sekitar_spasi_recursive(text, i=1):
    if i >= len(text) - 1:
        return 0

    if text[i] == ' ' and text[i-1] != ' ' and text[i+1] != ' ':
        return 1 + huruf_sekitar_spasi_recursive(text, i + 1)
    else:
        return huruf_sekitar_spasi_recursive(text, i + 1)

# Iteratif
def huruf_sekitar_spasi_iterative(text):
    count = 0
    for i in range(1, len(text) - 1):
        if text[i] == ' ' and text[i-1] != ' ' and text[i+1] != ' ':
            count += 1
    return count

# Grafik untuk menyimpan data
n_values = []
recursive_times = []
iterative_times = []

# Fungsi untuk memperbarui grafik
def update_graph():
    recursive_times_ms = [t * 1000 for t in recursive_times]
    iterative_times_ms = [t * 1000 for t in iterative_times]

    plt.figure(figsize=(12, 7))
    plt.plot(n_values, recursive_times_ms, label='Recursive', marker='o',
             linestyle='-', color='#2E86DE', linewidth=2, markersize=8)
    plt.plot(n_values, iterative_times_ms, label='Iterative', marker='s',
             linestyle='-', color='#FF8C42', linewidth=2, markersize=8)

    plt.title('Performance Comparison: Recursive vs Iterative', fontsize=16, fontweight='bold')
    plt.xlabel('Input Length (n)', fontsize=13)
    plt.ylabel('Execution Time (milliseconds)', fontsize=13)
    plt.legend(fontsize=11, loc='best')
    plt.grid(True, alpha=0.3, linestyle='--')

    plt.ticklabel_format(style='plain', axis='y')

    plt.tight_layout()
    plt.show()

# Fungsi untuk mencetak tabel waktu eksekusi
def print_execution_table():
    table = PrettyTable()
    table.field_names = ["n", "Recursive Time (ms)", "Iterative Time (ms)"]
    min_len = min(len(n_values), len(recursive_times), len(iterative_times))

    for i in range(min_len):
        rec_time = f"{recursive_times[i]:.8f}"
        iter_time = f"{iterative_times[i]:.8f}"
        table.add_row([n_values[i], rec_time, iter_time])

    print(table)

def jumlah_kata(text):
    return len(text.split())

def jumlah_spasi(text):
    return text.count(' ')

# Program utama
while True:
    text = input("Masukkan kalimat (atau ketik 'exit' untuk keluar): ")
    if text.lower() == "exit":
        print("Program selesai. Terima kasih!")
        break

    n = len(text)
    n_values.append(n)

    # Rekursif
    start_time = time.time()
    huruf_sekitar_spasi_recursive(text)
    elapsed_recursive = time.time() - start_time
    recursive_times.append(float(f"{elapsed_recursive:.6f}"))

    # Iteratif
    start_time = time.time()
    huruf_sekitar_spasi_iterative(text)
    elapsed_iterative = time.time() - start_time
    iterative_times.append(float(f"{elapsed_iterative:.6f}"))

    # Hitung kata & spasi
    word_count = jumlah_kata(text)
    space_count = jumlah_spasi(text)

    print(f"\nJumlah kata  : {word_count}")
    print(f"Jumlah spasi : {space_count}\n")

    # Cetak tabel sementara
    print_execution_table()

    # PILIHAN y/t
    lanjut = input("Lanjut input data? (y/t): ").lower()

    if lanjut == "y":
        continue
    elif lanjut == "t":
        update_graph()
        print("Program selesai. Terima kasih!")
        break
    else:
        print("Input tidak valid, dianggap 't'")
        update_graph()
        break