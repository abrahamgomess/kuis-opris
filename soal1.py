from fractions import Fraction

def format_frac(val):
    if val is None or val == float('inf'): return "-"
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        return f"{val.numerator}/{val.denominator}"
    return str(val)

def format_bigm(m, real):
    if m == 0 and real == 0: return "0"
    
    r_str = format_frac(real)
    if m == 0: return r_str
    
    m_str = "M" if m == 1 else ("-M" if m == -1 else f"{format_frac(m)}M")
    
    if real == 0: return m_str
    if real > 0: return f"{m_str}+{r_str}"
    return f"{m_str}{r_str}"

def print_tableau(iter_num, variables, C, Cb, basis, A, b, zj, c_bar, Z, thetas):
    # Menyusun data baris per baris untuk dihitung lebarnya
    headers = ['CB', 'Basis'] + variables + ['RK', 'θ']
    cj_row = ['', 'Cj'] + [format_bigm(*c) for c in C] + ['', '']
    
    data_rows = []
    for i in range(len(basis)):
        row = [format_bigm(*Cb[i]), variables[basis[i]]]
        for j in range(len(variables)):
            row.append(format_frac(A[i][j]))
        row.append(format_frac(b[i]))
        row.append(format_frac(thetas[i]))
        data_rows.append(row)
        
    zj_row = ['Zj', f'Z={format_bigm(*Z)}'] + [format_bigm(*z) for z in zj] + ['', '']
    cbar_row = ['', 'C_j-Z_j'] + [format_bigm(*cb) for cb in c_bar] + ['', '']
    
    # Kumpulkan semua baris untuk mencari max_width tiap kolom
    all_rows = [cj_row, headers] + data_rows + [zj_row, cbar_row]
    
    # Hitung lebar maksimum tiap kolom (+2 untuk spasi padding)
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
    print("=========================================================================")
    print("Bentuk Kanonik (Metode Big-M)")
    print("=========================================================================")
    print("Max Z = 4x11 - 3x12 + 6x21 - x22 + 0S1..0S10 - M(A1) - M(A2) - M(A3) - M(A4)")
    print("Subject to:")
    print("   x11         + x21         + S1                                  = 40000")
    print("         x12         + x22        + S2                             = 60000")
    print("   x11 + x12                                 + S3                = 100000")
    print("   x11 + x12                                      - S4      + A1 = 50000")
    print("               x21 + x22                                 + S5      = 20000")
    print("               x21 + x22                                      - S6 + A2 = 5000")
    print("  2x11 - 8x12                                              + S7  = 0")
    print("             2x21 - 8x22                                         + S8 = 0")
    print("  -x11 + 10x12                                              - S9 + A3 = 0")
    print("             -6x21 + 5x22                                        - S10 + A4 = 0")
    print("x11, x12, x21, x22, S1..S10, A1..A4 >= 0")
    print("=========================================================================\n")

    variables = ['x11', 'x12', 'x21', 'x22', 'S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7', 'S8', 'S9', 'S10', 'A1', 'A2', 'A3', 'A4']
    
    C = [(Fraction(0), Fraction(4)), (Fraction(0), Fraction(-3)), (Fraction(0), Fraction(6)), (Fraction(0), Fraction(-1))]
    C += [(Fraction(0), Fraction(0))] * 10
    C += [(Fraction(-1), Fraction(0))] * 4
    
    A_raw = [
        [1,  0, 1, 0,  1, 0, 0, 0, 0, 0, 0, 0, 0, 0,  0, 0, 0, 0], 
        [0,  1, 0, 1,  0, 1, 0, 0, 0, 0, 0, 0, 0, 0,  0, 0, 0, 0], 
        [1,  1, 0, 0,  0, 0, 1, 0, 0, 0, 0, 0, 0, 0,  0, 0, 0, 0], 
        [1,  1, 0, 0,  0, 0, 0,-1, 0, 0, 0, 0, 0, 0,  1, 0, 0, 0], 
        [0,  0, 1, 1,  0, 0, 0, 0, 1, 0, 0, 0, 0, 0,  0, 0, 0, 0], 
        [0,  0, 1, 1,  0, 0, 0, 0, 0,-1, 0, 0, 0, 0,  0, 1, 0, 0], 
        [2, -8, 0, 0,  0, 0, 0, 0, 0, 0, 1, 0, 0, 0,  0, 0, 0, 0], 
        [0,  0, 2,-8,  0, 0, 0, 0, 0, 0, 0, 1, 0, 0,  0, 0, 0, 0], 
        [-1,10, 0, 0,  0, 0, 0, 0, 0, 0, 0, 0,-1, 0,  0, 0, 1, 0], 
        [0,  0,-6, 5,  0, 0, 0, 0, 0, 0, 0, 0, 0,-1,  0, 0, 0, 1]  
    ]
    A = [[Fraction(val) for val in row] for row in A_raw]
    
    b_raw = [40000, 60000, 100000, 50000, 20000, 5000, 0, 0, 0, 0]
    b = [Fraction(val) for val in b_raw]
    
    basis = [4, 5, 6, 14, 8, 15, 10, 11, 16, 17]
    Cb = [C[i] for i in basis]
    
    iteration = 1
    max_iters = 25 
    
    while iteration <= max_iters:
        zj = []
        c_bar = []
        for j in range(len(C)):
            zj_m = sum(Cb[i][0] * A[i][j] for i in range(len(b)))
            zj_real = sum(Cb[i][1] * A[i][j] for i in range(len(b)))
            zj.append((zj_m, zj_real))
            c_bar.append((C[j][0] - zj_m, C[j][1] - zj_real))
            
        Z_m = sum(Cb[i][0] * b[i] for i in range(len(b)))
        Z_real = sum(Cb[i][1] * b[i] for i in range(len(b)))
        Z = (Z_m, Z_real)
        
        is_optimal = True
        j_in = -1
        best_cbar = (Fraction(0), Fraction(0))
        
        for j in range(len(c_bar)):
            m_val, r_val = c_bar[j]
            if m_val > 0 or (m_val == 0 and r_val > 0):
                is_optimal = False
                if m_val > best_cbar[0] or (m_val == best_cbar[0] and r_val > best_cbar[1]):
                    best_cbar = (m_val, r_val)
                    j_in = j
            
        thetas = [None] * len(b)
        if not is_optimal:
            for i in range(len(b)):
                if A[i][j_in] > 0:
                    thetas[i] = b[i] / A[i][j_in]
                else:
                    thetas[i] = float('inf')
        
        print_tableau(iteration, variables, C, Cb, basis, A, b, zj, c_bar, Z, thetas)
        
        if is_optimal:
            print("\n>> KESIMPULAN: Baris C_j - Z_j sudah tidak ada yang bernilai positif. Tabel sudah OPTIMAL!")
            print(f">> Nilai Laba Maksimum (Z) = {format_frac(Z[1])}")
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