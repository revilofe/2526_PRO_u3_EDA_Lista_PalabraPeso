"""
Este programa intenta ordenar una lista de palabras, por orden de parecido, respecto a una palabra introducida por el usuario. Para ello, utilizará la siguiente metrica que consistirá en contar el número de letras que las palabras de la lista tienen similares a las letras de la palabra introducida por el usuario.

Por ejemplo, si la palabra introducida por el usuario es "Colon" y la lista de palabras es ["Colombia", "Nicaragua", "Canada", "Peru"], el programa debería ordenar la lista como ["Colombia", "Canada", "Nicaragua", "Peru"], ya que
Para "Colombia" se cuenta de la siguiente manera:
- La letra 'C' es igual a la 'C' y aparece 1 vez en Colombia
- La letra 'o' es igual a la 'o' y aparece 2 veces en Colombia
- La letra 'l' es igual a la 'l' y aparece 1 vez en Colombia
- la letra 'o' es igual a la 'o' y aparece 2 veces en Colombia
- La letra 'n' no aparece en Colombia.
Por lo tanto, en total hay 1 + 2 + 1 + 2 + 0 = 6 sería el peso.

Para "Nicaragua":
- La letra 'C' es igual a la 'c' y aparece 1 vez en Nicaragua
- La letra 'o' no aparece en Nicaragua
- La letra 'l' no aparece en Nicaragua
- la letra 'o' no aparece en Nicaragua
- La letra 'n' es igual a la 'N' y aparece 1 vez en Nicaragua.
Por lo tanto, en total hay 1 + 0 + 0 + 0 + 1 = 2 sería el peso.
Y así sucesivamente para las demás palabras.

La lista se ordenará de mayor a menor peso, de forma que las palabras más parecidas a la palabra introducida por el usuario aparezcan primero. Se mostrará asi:
1. Colombia (peso: 6)
2. Canada (peso: 2)
3. Nicaragua (peso: 2)
4. Peru (peso: 0)

---

Con el presente ejercicio pretendo mostrar el uso de estructuras de datos listas. Y como **creándome una estructura
de datos adecuada** para mi problema, puedo resolverlo de forma sencilla.

La estructura de datos que he elegido es una lista de tuplas, donde cada tupla contiene una palabra y su peso. De
esta forma, puedo ordenar la lista de tuplas por el segundo elemento (el peso) de forma sencilla utilizando la
función `sort()` con un **key** personalizado.

La key personalizado es una función lambda que toma una tupla y devuelve su segundo elemento, el peso. De esta forma, la función `sort()` ordena la lista de tuplas por el peso de cada palabra.

Una vez ordenada la lista, puedo mostrar el resultado de forma clara y concisa.

Un ejemplo de la estructura de datos utilizada es la siguiente:
weighted_words = [("Colombia", 6), ("Canada", 2), ("Nicaragua", 2), ("Peru", 0)]

"""


def calculate_weight(word:str, user_word:str)-> int:
    """Calcula el peso de una palabra en función de la similitud con la palabra del usuario.
        :param word: La palabra de la lista.
        :param user_word: La palabra introducida por el usuario.
        :return: El peso de la palabra.
    """
    weight = 0
    for char in user_word:
        weight += word.lower().count(char.lower())
    return weight

def get_valid_word_from_user()-> str:
    """Pide al usuario que introduzca una palabra válida (no vacía).
        :return: La palabra introducida por el usuario.
    """
    user_word = ""
    while not user_word:
        user_word = input("Introduce una palabra: ").strip()
    return user_word


def show_result(weighted_words:list[tuple[str, int]])-> None:
    """Muestra la lista de palabras ordenadas por peso.
        :param weighted_words: Lista de tuplas (palabra, peso).
    """
    print("Palabras ordenadas por parecido:")
    for i, (word, weight) in enumerate(weighted_words, start=1):
        print(f"{i}. {word} (peso: {weight})")


def create_weighted_list(user_word:str) -> list[tuple[str, int]]:
    """Crea una lista de tuplas (palabra, peso) a partir de la lista de palabras y la palabra del usuario.
        :param user_word: La palabra introducida por el usuario.
        :return: Lista de tuplas (palabra, peso).
    """
    weighted_words = [(word, calculate_weight(word, user_word)) for word in words]
    return weighted_words


# 30 palabras aleatorias a ordenar, que tienen que ver con cosas, sitios, etc relacionados con un instituto
words = ["Estudiante", "Profesor", "Aula", "Biblioteca", "Laboratorio", "Computadora", "Examen", "Tarea","Horario",
         "Cafeteria", "Deporte", "Club", "Recreo", "Uniforme", "Mochila", "Pizarra", "Proyector", "Asignatura", "Materia", "Graduacion", "Inscripcion", "Orientacion", "Consejero", "Director",
         "Subdirector", "Secretaria", "Pasillo", "Escalera", "Ascensor", "Baño", "Patio"
         ]

def ordenaPor(x:tuple[str,int])-> int:
    """Función auxiliar para ordenar por peso.
    :param palabraYPeso: Tupla (palabra, peso).
    :return: El peso de la palabra.ç
    Ej: ordenaPor(("Colombia", 6)) devuelve 6
    """
    return x[1]


def main():

    user_word = get_valid_word_from_user() # Obtener palabra del usuario
    weighted_words = create_weighted_list(user_word) # Crear lista ponderada
    weighted_words.sort(key=lambda x: x[1], reverse=True) # Ordenar por peso
    show_result(weighted_words) # Mostrar resultado

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()

