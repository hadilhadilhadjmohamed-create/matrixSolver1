class ASCIIVisualizer:
    """Affiche joliment les matrices et vecteurs dans le terminal."""

    def __init__(self, precision=2):
        self.precision = precision

    def format_number(self, number):
        return f"{number:.{self.precision}f}"

    def display_matrix(self, matrix, title="Matrice A"):
        if not matrix:
            print(f"{title} est vide.")
            return

        print(f"\n=== {title} ===")
        col_widths = [max(len(self.format_number(row[i])) for row in matrix) for i in range(len(matrix[0]))]

        for row in matrix:
            line = " | ".join(self.format_number(row[i]).rjust(col_widths[i]) for i in range(len(row)))
            print(f"[ {line} ]")

    def display_vector(self, vector, title="Vecteur b"):
        if not vector:
            print(f"{title} est vide.")
            return

        print(f"\n=== {title} ===")
        for val in vector:
            print(f"[ {self.format_number(val)} ]")
