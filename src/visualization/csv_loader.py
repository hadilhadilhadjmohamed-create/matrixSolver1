import csv

class CSVLoader:
    """Charge une matrice A et un vecteur b depuis un fichier CSV."""

    @staticmethod
    def load_matrix_vector(file_path):
        """
        Lecture d'un fichier CSV au format :
        a11,a12,...,a1n,b1
        a21,a22,...,a2n,b2
        ...
        """
        matrix = []
        vector = []

        try:
            with open(file_path, newline='', encoding='utf-8') as csvfile:
                reader = csv.reader(csvfile)
                for row in reader:
                    if not row:
                        continue
                    *row_values, b_val = row  # dernier élément est b
                    matrix.append([float(val) for val in row_values])
                    vector.append(float(b_val))
            return matrix, vector
        except Exception as e:
            print(f"⚠️ Erreur lecture CSV : {e}")
            return None, None
