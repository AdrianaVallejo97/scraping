import wikipedia
from collections import Counter
import re

def limpiar_texto(texto):
    """Elimina caracteres especiales y convierte el texto a minúsculas."""
    texto = re.sub(r'[^\w\s]', '', texto)  # Quitar caracteres especiales
    return texto.lower()

def extraer_palabras_clave(texto, max_palabras=5):
    """Extrae las palabras clave más comunes del texto."""
    palabras = limpiar_texto(texto).split()
    conteo = Counter(palabras)
    palabras_comunes = [palabra for palabra, _ in conteo.most_common(max_palabras)]
    return " ".join(palabras_comunes)

def buscar_en_wikipedia(texto):
    """
    Realiza una búsqueda en Wikipedia basada en el texto proporcionado.
    
    Args:
        texto (str): Texto de entrada (puede ser una noticia o comentario).       
    Returns:
        dict: Resultados de la búsqueda, incluyendo el título y un extracto.
    """
    try:
        wikipedia.set_lang('es')  # Establecer idioma en español
        palabras_clave = extraer_palabras_clave(texto)  # Extraer palabras clave
        resultados = wikipedia.search(palabras_clave, results=10)  # Obtener hasta 10 resultados

        if not resultados:
            return {"mensaje": "No se encontraron resultados en Wikipedia."}

        # Si hay múltiples resultados, pedir al usuario que elija uno
        if len(resultados) > 1:
            print("\nConsulta demasiado ambigua. Por favor, elige una opción:")
            for i, resultado in enumerate(resultados[:10]):  # Mostrar máximo 10 opciones
                print(f"{i + 1}. {resultado}")
            print("0. Ninguna de estas opciones (realizar otra búsqueda)")

            while True:
                try:
                    opcion = int(input("Ingresa el número de la opción deseada: "))
                    if 1 <= opcion <= len(resultados):
                        seleccion = resultados[opcion - 1]
                        break
                    elif opcion == 0:
                        nuevo_texto = input("Ingresa un texto más específico para buscar en Wikipedia: ")
                        return buscar_en_wikipedia(nuevo_texto)
                    else:
                        print("Por favor, ingresa un número válido.")
                except ValueError:
                    print("Entrada no válida. Ingresa un número.")

        else:
            seleccion = resultados[0]

        # Obtener resumen del artículo seleccionado
        resumen = wikipedia.summary(seleccion, sentences=2)
        return {"título": seleccion, "resumen": resumen}

    except wikipedia.exceptions.DisambiguationError as e:
        print("\nConsulta demasiado ambigua. Aquí tienes algunas opciones:")
        sugerencias = e.options[:10]  # Mostrar máximo 10 opciones
        for i, sugerencia in enumerate(sugerencias):
            print(f"{i + 1}. {sugerencia}")
        print("0. Ninguna de estas opciones (realizar otra búsqueda)")

        while True:
            try:
                opcion = int(input("Ingresa el número de la opción deseada: "))
                if 1 <= opcion <= len(sugerencias):
                    seleccion = sugerencias[opcion - 1]
                    resumen = wikipedia.summary(seleccion, sentences=2)
                    return {"título": seleccion, "resumen": resumen}
                elif opcion == 0:
                    nuevo_texto = input("Ingresa un texto más específico para buscar en Wikipedia: ")
                    return buscar_en_wikipedia(nuevo_texto)
                else:
                    print("Por favor, ingresa un número válido.")
            except ValueError:
                print("Entrada no válida. Ingresa un número.")

    except Exception as e:
        return {"error": str(e)}

# Solicitar texto al usuario
texto_usuario = input("Ingresa un texto para buscar en Wikipedia: ")
resultado = buscar_en_wikipedia(texto_usuario)

# Mostrar el resultado
print("\nResultado:")
print(resultado)
