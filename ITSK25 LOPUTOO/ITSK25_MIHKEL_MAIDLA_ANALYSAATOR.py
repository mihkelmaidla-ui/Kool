import os

FILE_NAME = "output.txt"


def read_matrix(path):
    matrix = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            stripped = line.strip()
            if not stripped:
                continue
            parts = stripped.split()
            row = [float(p) for p in parts]
            matrix.append(row)
    return matrix


def print_matrix(matrix):
    print("Maatriks: ")
    for r in matrix:
        def _fmt(x):
            try:
                if float(x).is_integer():
                    return f"{int(x):02d}"
            except Exception:
                pass
            return str(x)

        print(" ".join(_fmt(x) for x in r))


def compute_row_sums(matrix):
    return [sum(r) for r in matrix]


def compute_col_sums(matrix):
    if not matrix:
        return []
    max_cols = max(len(r) for r in matrix)
    col_sums = [0.0] * max_cols
    for r in matrix:
        for i in range(max_cols):
            if i < len(r):
                col_sums[i] += r[i]
            else:
                col_sums[i] += 0
    return col_sums


def find_min_max(matrix):
    flat = [x for r in matrix for x in r]
    if not flat:
        return None, None
    return min(flat), max(flat)


def main():
    cwd = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(cwd, FILE_NAME)
    if not os.path.exists(path):
        print(f"Faili ei leitud: {path}")
        return

    try:
        matrix = read_matrix(path)
    except ValueError as e:
        print(f"Numbrite lugemine ei õnnestunud: {e}")
        return

    if not matrix:
        print("Failis ei leitud numbreid või maatriks on tühi.")
        return

    print_matrix(matrix)
    
    print()
    print("Rea summad: ")
    row_sums = compute_row_sums(matrix)
    for idx, s in enumerate(row_sums, start=1):
        if float(s).is_integer():
            s_print = int(s)
        else:
            s_print = s
        print(f"Rida {idx} : {s_print}")

  
    print()
    print("Veeru summad: ")
    col_sums = compute_col_sums(matrix)
    for idx, s in enumerate(col_sums, start=1):
        if float(s).is_integer():
            s_print = int(s)
        else:
            s_print = s
        print(f"Veerg {idx}: {s_print}")


    print()

    mn, mx = find_min_max(matrix)
    print(f"Suurim arv: {int(mx) if float(mx).is_integer() else mx}")
    print(f"Väikseim arv: {int(mn) if float(mn).is_integer() else mn}")
   


if __name__ == "__main__":
    main()
