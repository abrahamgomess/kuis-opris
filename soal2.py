from fractions import Fraction

def format_frac(val):
    if val is None or val == float('inf'): return "-"
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        return f"{val.numerator}/{val.denominator}"
    return str(val)

def print_tableau(iter_num, variables, C, Cb, basis, A, b, zj, c_bar, Z, thetas):
    headers = ['CB', 'Basis'] + variables + ['RK', 'θ']
    cj_row = ['', 'Cj'] + [format_frac(c) for c in C] + ['', '']
    
    data_rows = []
    for i in range(len(basis)):
        row = [format_frac(Cb[i]), variables[basis[i]]]
        for j in range(len(variables)):
            row.append(format_frac(A[i][j]))
        row.append(format_frac(b[i]))
        row.append(format_frac(thetas[i]))
        data_rows.append(row)
        
    zj_row = ['Zj', f'Z={format_frac(Z)}'] + [format_frac(z) for z in zj] + ['', '']
    cbar_row = ['', 'Cj-Zj'] + [format_frac(cb) for cb in c_bar] + ['', '']
    
    all_rows = [cj_row, headers] + data_rows + [zj_row, cbar_row]
    col_widths = [max(len(str(item)) for item in col) + 2 for col in zip(*all_rows)]
    
    def print_separator():
        print("+" + "+".join(["-" * w for w in col_widths]) + "+")
        
    def print_row(row_data):
        cells = [f"{str(item):^{col_widths[idx]}}" for idx, item in enumerate(row_data)]
        print("|" + "|".join(cells) + "|")

    print(f"\nTabel {iter_num}.")
    print_separator()
    print_row(cj_row)
    print_row(headers)
    print_separator()
    for row in data_rows:
        print_row(row)
    print_separator()
    print_row(zj_row)
    print_row(cbar_row)
    print_separator()

def main():
    # Menampilkan Fungsi Tujuan dan Pembatas di Terminal
    print("=========================================================================")
    print("Solusi Simpleks Standar - Alokasi Hasil Pertanian (9 Variabel Keputusan)")
    print("=========================================================================")
    print("Maksimumkan Z = 1000(x11 + x21 + x31) + 750(x12 + x22 + x32) + 250(x13 + x23 + x33)\n")
    print("Dengan pembatas (telah ditambahkan variabel Slack S1-S9):")
    print(" [Kendala Lahan Maksimal]")
    print("  1. x11 + x12 + x13 + S1 = 400")
    print("  2. x21 + x22 + x23 + S2 = 600")
    print("  3. x31 + x32 + x33 + S3 = 300\n")
    print(" [Kendala Alokasi Air Maksimal]")
    print("  4. 3x11 + 2x12 + 1x13 + S4 = 600")
    print("  5. 3x21 + 2x22 + 1x23 + S5 = 800")
    print("  6. 3x31 + 2x32 + 1x33 + S6 = 375\n")
    print(" [Kendala Kuota Maksimal]")
    print("  7. x11 + x21 + x31 + S7 = 600")
    print("  8. x12 + x22 + x32 + S8 = 500")
    print("  9. x13 + x23 + x33 + S9 = 325\n")
    print(" Syarat: x_ij >= 0, S_k >= 0")
    print("=========================================================================\n")

    variables = ['x11', 'x12', 'x13', 'x21', 'x22', 'x23', 'x31', 'x32', 'x33', 
                 'S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7', 'S8', 'S9']
    
    C = [Fraction(x) for x in [1000, 750, 250, 1000, 750, 250, 1000, 750, 250]] + [Fraction(0)] * 9
    
    A_raw = [
        [1, 1, 1, 0, 0, 0, 0, 0, 0], 
        [0, 0, 0, 1, 1, 1, 0, 0, 0], 
        [0, 0, 0, 0, 0, 0, 1, 1, 1], 
        [3, 2, 1, 0, 0, 0, 0, 0, 0], 
        [0, 0, 0, 3, 2, 1, 0, 0, 0], 
        [0, 0, 0, 0, 0, 0, 3, 2, 1], 
        [1, 0, 0, 1, 0, 0, 1, 0, 0], 
        [0, 1, 0, 0, 1, 0, 0, 1, 0], 
        [0, 0, 1, 0, 0, 1, 0, 0, 1]  
    ]
    
    for i in range(9):
        slack_row = [0] * 9
        slack_row[i] = 1
        A_raw[i].extend(slack_row)
        
    A = [[Fraction(val) for val in row] for row in A_raw]
    b = [Fraction(x) for x in [400, 600, 300, 600, 800, 375, 600, 500, 325]]
    
    basis = list(range(9, 18))
    Cb = [C[i] for i in basis]
    
    iteration = 1
    max_iters = 20
    
    while iteration <= max_iters:
        zj = [sum(Cb[i] * A[i][j] for i in range(len(b))) for j in range(len(C))]
        c_bar = [C[j] - zj[j] for j in range(len(C))]
        Z = sum(Cb[i] * b[i] for i in range(len(b)))
        
        is_optimal = all(val <= 0 for val in c_bar)
        j_in = max(range(len(c_bar)), key=lambda j: c_bar[j]) if not is_optimal else -1
            
        thetas = [None] * len(b)
        if not is_optimal:
            for i in range(len(b)):
                if A[i][j_in] > 0:
                    thetas[i] = b[i] / A[i][j_in]
                else:
                    thetas[i] = float('inf')
        
        print_tableau(iteration, variables, C, Cb, basis, A, b, zj, c_bar, Z, thetas)
        
        if is_optimal:
            print("\n>> KESIMPULAN: Baris Cj - Zj sudah tidak ada yang bernilai positif. Tabel sudah OPTIMAL!")
            print(f">> Total Laba Maksimum (Z) = ${format_frac(Z)}")
            print("\nAlokasi Lahan Optimal:")
            for i in range(9):
                var_name = variables[i]
                val = b[basis.index(i)] if i in basis else 0
                if val > 0:
                    print(f"- {var_name} = {format_frac(val)} m^2")
            break
            
        if all(t == float('inf') for t in thetas if t is not None):
            print("\n>> KESIMPULAN: Solusi Tidak Terbatas (Unbounded).")
            break
            
        i_out = min(range(len(thetas)), key=lambda i: thetas[i] if thetas[i] is not None else float('inf'))
        
        print(f"-> Variabel Masuk (Entering Kolom) : {variables[j_in]}")
        print(f"-> Variabel Keluar (Leaving Baris) : {variables[basis[i_out]]}")
        print(f"-> Elemen Pivot                    : {format_frac(A[i_out][j_in])}\n")
        
        pivot = A[i_out][j_in]
        A[i_out] = [val / pivot for val in A[i_out]]
        b[i_out] = b[i_out] / pivot
        
        for i in range(len(b)):
            if i != i_out:
                factor = A[i][j_in]
                A[i] = [A[i][k] - factor * A[i_out][k] for k in range(len(C))]
                b[i] = b[i] - factor * b[i_out]
                
        basis[i_out] = j_in
        Cb[i_out] = C[j_in]
        iteration += 1

if __name__ == "__main__":
    main()