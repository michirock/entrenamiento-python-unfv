questions = [
    {
        "id": 1,
        "type": "complete",
        "question": "Completa el código para imprimir un mensaje de inicio de turno.",
        "code": "print('Hola, ___!')",
        "answer": "UNFV",
        "hint": "Las siglas de tu universidad",
        "concept": "Impresión en consola",
        "concept_example": "print('Hola Mundo')"
    },
    {
        "id": 2,
        "type": "predict",
        "question": "¿Qué se imprimirá al calcular el pago de la jornada?",
        "code": "horas = 8\npago_hora = 15\nprint(horas * pago_hora)",
        "answer": "120",
        "hint": "Multiplicación básica (8 x 15)",
        "concept": "Variables y Operaciones Matemáticas",
        "concept_example": "produccion = 50 * 2\nprint(produccion) # Imprime 100"
    },
    {
        "id": 3,
        "type": "complete",
        "question": "Completa el método para convertir el texto a mayúsculas.",
        "code": "maquina = 'torno'\nprint(maquina.___())",
        "answer": "upper",
        "hint": "Empieza con 'u' y termina en 'pper'",
        "concept": "Manipulación de Strings (Cadenas de texto)",
        "concept_example": "texto = 'planta'\nprint(texto.upper()) # Imprime 'PLANTA'"
    },
    {
        "id": 4,
        "type": "complete",
        "question": "Completa la función para descubrir qué tipo de dato es la temperatura.",
        "code": "temp_gpu = 65.5\nprint(___(temp_gpu))",
        "answer": "type",
        "hint": "La función se llama 'type'",
        "concept": "Tipos de Datos",
        "concept_example": "decimal = 10.5\nprint(type(decimal)) # <class 'float'>"
    },
    {
        "id": 5,
        "type": "complete",
        "question": "Completa el código para crear una lista vacía de herramientas.",
        "code": "herramientas = ___",
        "answer": "[]",
        "hint": "Corchetes vacíos",
        "concept": "Creación de Listas",
        "concept_example": "mi_lista = []\notra_lista = [1, 2, 3]"
    },
    {
        "id": 6,
        "type": "predict",
        "question": "¿Qué valor imprimirá este código al acceder a la lista de mermas?",
        "code": "mermas = [2, 5, 1]\nprint(mermas[1])",
        "answer": "5",
        "hint": "Recuerda que en Python los índices empiezan a contar desde el cero (0).",
        "concept": "Índices de Listas",
        "concept_example": "lote = [10, 20, 30]\nprint(lote[0]) # Imprime 10"
    },
    {
        "id": 7,
        "type": "complete",
        "question": "Completa el método para agregar 'Motor' al final del inventario.",
        "code": "inventario = ['Cable']\ninventario.___('Motor')",
        "answer": "append",
        "hint": "El método significa 'adjuntar' o 'añadir' en inglés",
        "concept": "Agregar elementos a Listas",
        "concept_example": "piezas = ['A', 'B']\npiezas.append('C')"
    },
    {
        "id": 8,
        "type": "complete",
        "question": "¿Qué función utilizas para saber cuántos elementos hay en la lista?",
        "code": "cantidad = ___(inventario)",
        "answer": "len",
        "hint": "Abreviatura de 'length' (longitud)",
        "concept": "Longitud de Listas",
        "concept_example": "total = len([1, 2, 3])\nprint(total) # Imprime 3"
    },
    {
        "id": 9,
        "type": "complete",
        "question": "Completa la condición para verificar si la temperatura es mayor o igual a 85.",
        "code": "if temp_gpu ___ 85:\n    print('Alerta de sobrecalentamiento')",
        "answer": ">=",
        "hint": "El signo mayor seguido del signo igual",
        "concept": "Condicionales (if)",
        "concept_example": "if stock > 10:\n    print('Stock suficiente')"
    },
    {
        "id": 10,
        "type": "complete",
        "question": "Completa la palabra clave que se ejecuta cuando la condición del 'if' NO se cumple.",
        "code": "if falla:\n    print('Revisar')\n___:\n    print('Todo en orden')",
        "answer": "else",
        "hint": "Significa 'si no' en inglés",
        "concept": "Condicionales (else)",
        "concept_example": "if estado == 'OK':\n    pasa()\nelse:\n    rechaza()"
    },
    {
        "id": 11,
        "type": "complete",
        "question": "Completa el ciclo que se repite 'mientras' el stock sea mayor a 0.",
        "code": "___ stock > 0:\n    vender_producto()",
        "answer": "while",
        "hint": "Significa 'mientras' en inglés",
        "concept": "Bucles Condicionales (while)",
        "concept_example": "while contador < 5:\n    contador += 1"
    },
    {
        "id": 12,
        "type": "complete",
        "question": "Completa la función para que el ciclo 'for' se repita exactamente 5 veces.",
        "code": "for i in ___(5):\n    procesar()",
        "answer": "range",
        "hint": "Genera un 'rango' de números",
        "concept": "Bucles controlados (for y range)",
        "concept_example": "for i in range(3):\n    print('Ejecutando')"
    },
    {
        "id": 13,
        "type": "complete",
        "question": "Completa la palabra clave para iterar 'dentro' de la lista de repuestos.",
        "code": "for repuesto ___ lista_repuestos:\n    revisar(repuesto)",
        "answer": "in",
        "hint": "Significa 'en' o 'adentro' en inglés",
        "concept": "Iterar sobre Listas (for in)",
        "concept_example": "for numero in [1, 2, 3]:\n    print(numero)"
    },
    {
        "id": 14,
        "type": "complete",
        "question": "Completa la palabra reservada que se usa para 'definir' una función nueva.",
        "code": "___ calcular_eficiencia(entrada, salida):\n    pass",
        "answer": "def",
        "hint": "Son las primeras 3 letras de la palabra 'definir'",
        "concept": "Definición de Funciones",
        "concept_example": "def saludar(nombre):\n    print('Hola ' + nombre)"
    },
    {
        "id": 15,
        "type": "complete",
        "question": "Completa la palabra reservada para 'devolver' un resultado al final de una función.",
        "code": "def sumar(a, b):\n    ___ a + b",
        "answer": "return",
        "hint": "Significa 'retornar' en inglés",
        "concept": "Retorno de Funciones",
        "concept_example": "def obtener_pi():\n    return 3.1416"
    }
]

def get_questions(n=15):
    # En lugar de seleccionar al azar, retornamos las preguntas en su orden exacto 
    # para asegurar que la dificultad vaya progresando.
    return questions[:n]