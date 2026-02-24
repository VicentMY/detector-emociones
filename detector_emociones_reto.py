"""
Programa en Python que analiza frases escritas por el usuario y genera un resultado visual en HTML según el análisis de emociones, usando estructuras de Python.

1. Pide al usuario que escriba una frase.
2. Analiza la frase usando un diccionario de emociones con puntuaciones.
3. Determina si la frase es Muy Positiva, Positiva, Neutra, Negativa o Muy Negativa según puntuación.
4. Genera un archivo resultado.html que muestra la frase y el resultado, con color de fondo según emoción.
5. Guarda un historial de frases y resultados con fecha y hora en historial.txt.
"""

import flet as ft
from datetime import datetime
import os
import json

WRK_DIR = os.path.dirname(__file__)
HTML_PATH = os.path.join(WRK_DIR, "resultado.html")
HISTORIAL_PATH = os.path.join(WRK_DIR, "historial.txt")

# Diccionario de palabras y puntuaciones
EMOCIONES_PATH = os.path.join(WRK_DIR, "emociones.json")
with open(EMOCIONES_PATH, "r", encoding="utf-8") as f:
    emociones = json.load(f)

# Diccionario de intensificadores
INTENS_PATH = os.path.join(WRK_DIR, "intensificadores.json")
with open(INTENS_PATH, "r", encoding="utf-8") as f:
    intensificadores = json.load(f)

# Colores según emoción
colores = {
    "Muy Positivo 😁": "lightgreen",
    "Positivo 🙂": "green",
    "Neutro 😐": "gray",
    "Negativo 🙁": "orange",
    "Muy Negativo 😢": "red"
}

# Entrada del usuario
def entrada_usuario():
    return input("Describe como te sientes en una frase: ")


# Calcular la puntuación total de la frase
def calcular_puntuacion(frase: str):
    puntuacion = 0
    palabras = frase.lower().split()

    i = 0
    while i < len(palabras):
        palabra = palabras[i]

        # La palabra está en emociones
        if palabra in emociones:
            puntuacion += emociones[palabra]

        # La palabra está en "intensificadores" y no es la última
        if palabra in intensificadores and i + 1 < len(palabras):
            siguiente = palabras[i + 1]

            # La siguiente está en "emociones"
            if siguiente in emociones:
                puntuacion += emociones[siguiente] * intensificadores[palabra]
                # Salta la siguiente iteración para no duplicar
                i += 2
                continue

        i += 1
    return puntuacion


# Determinar la emoción según la puntuación
def determinar_emocion(puntuacion: float):
    if puntuacion >= 2:
        return "Muy Positivo 😁"
    elif puntuacion > 0:
        return "Positivo 🙂"
    elif puntuacion == 0:
        return "Neutro 😐"
    elif puntuacion < 0 and puntuacion > -2:
        return "Negativo 🙁"
    else:
        return "Muy Negativo 😢"

# Generar el archivo HTML
def generar_html(frase: str, puntuacion: float, emocion: str):
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(f"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <title>Análisis de Emociones</title>
            <style>
                body {{
                    background-color: {colores[emocion]};
                    font-family: Arial, sans-serif;
                    text-align: center;
                    padding: 50px;
                }}
                h1 {{
                    color: white;
                }}
                p {{
                    font-size: 20px;
                }}
                .card {{
                    background-color: white;
                    padding: 40px;
                    border-radius: 15px;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
                    color: black;
                    text-align: center;
                    max-width: 500px;
                    width: 90%;
                    margin: 0 auto;
                }}
            </style>
        </head>
        <body>
            <h1>Análisis de Emociones</h1>
            <div class="card">
                <p><strong>Frase:</strong> {frase}</p>
                <p><strong>Puntuación:</strong> {puntuacion}</p>
                <p><strong>Emoción:</strong> {emocion}</p>
            </div>
        </body>
        </html>
        """)

# Guardar el historial
def guardar_historial(frase: str, puntuacion: float, emocion: str):
    ahora = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    with open(HISTORIAL_PATH, "a", encoding="utf-8") as f:
        f.write(f"{ahora}: {frase} | {emocion} ({puntuacion})\n")


# Interfaz gráfica con Flet (https://pypi.org/project/flet/)
def main(page: ft.Page):
    page.title = "Detector de emociones"

    # Fijar el tamaño de la ventana
    page.window.resizable = False
    page.window.height = 700
    page.window.width = 700

    # Alineación de los controles
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Margenes interiores
    page.padding = 10

    # Tema de la página
    page.theme_mode = ft.ThemeMode.LIGHT
    page.theme = ft.Theme(color_scheme_seed="indigo", use_material3=True)

    # Card personalizado
    def my_card(frase: str, puntuacion: float, emocion: str):
        # Aumenta la visibilidad cuando la emoción es neutra
        color = "black" if emocion == "Neutro 😐" else "white"

        return ft.Card(
            bgcolor=colores[emocion],
            shadow_color=ft.Colors.ON_SURFACE_VARIANT,
            content=ft.Column(
                width=400,
                controls=[
                ft.Text(
                    margin=10,
                    spans=[
                        ft.TextSpan("Frase: ", ft.TextStyle(weight=ft.FontWeight.BOLD, color=color, size=20)),
                        ft.TextSpan(frase, ft.TextStyle(color=color, size=20)),
                    ],
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    margin=10,
                    spans=[
                        ft.TextSpan("Puntuación: ", ft.TextStyle(weight=ft.FontWeight.BOLD, color=color, size=20)),
                        ft.TextSpan(str(puntuacion), ft.TextStyle(color=color, size=20)),
                    ],
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    margin=10,
                    spans=[
                        ft.TextSpan("Emoción: ", ft.TextStyle(weight=ft.FontWeight.BOLD, color=color, size=20)),
                        ft.TextSpan(emocion, ft.TextStyle(color=color, size=20)),
                    ],
                    text_align=ft.TextAlign.CENTER,
                ),
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER)
        )

    # Función que se ejecuta al presionar el botón
    def analizar(e):
        frase = texto_frase.value
        puntuacion = calcular_puntuacion(frase)
        emocion = determinar_emocion(puntuacion)

        generar_html(frase, puntuacion, emocion)
        guardar_historial(frase, puntuacion, emocion)

        cont_resultado.content = my_card(frase, puntuacion, emocion)
        page.update()

    # Controles de la página
    # Encabezado
    header_titulo = ft.Text(
        "😁🙂 Análisis de emociones 🙁😢",
        size=24,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER,
    )

    # Entrada del usuario
    texto_frase = ft.TextField(
        label="Describe como te sientes en una frase", expand=True)

    # Botón analizar
    btn_analizar = ft.Button(
        content=ft.Row([
            ft.Icon(ft.Icons.ANALYTICS),
            ft.Text("Analizar", size=20),
        ]),
        width=160,
        on_click=analizar,
    )

    # Contenedor resultado
    cont_resultado = ft.Container()

    # Agregar los controles a la página
    page.add(
        ft.Column(
            width=450,
            spacing=50,
            scroll=True,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                header_titulo,
                texto_frase,
                btn_analizar,
                cont_resultado,
            ],
        )
    )


# Ejecutar el programa
if __name__ == "__main__":
    # Con interfaz gráfica
    ft.run(main)

    # Sin interfaz gráfica
    # frase = entrada_usuario()
    # puntuacion = calcular_puntuacion(frase)
    # emocion = determinar_emocion(puntuacion)
    # generar_html(frase, puntuacion, emocion)
    # guardar_historial(frase, puntuacion, emocion)
