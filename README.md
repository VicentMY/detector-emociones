# Detector de Emociones 🎭

Este es un programa en Python que analiza el sentimiento de frases introducidas por el usuario, determinando si la emoción expresada es positiva, neutra o negativa. Cuenta con una interfaz gráfica moderna construida con **Flet** y genera reportes automáticos en **HTML**.

## 🚀 Características

- **Análisis de Sentimiento**: Evalúa frases basándose en un diccionario de palabras con puntuaciones emocionales.
- **Intensificadores**: Soporta palabras como "muy", "bastante" o "increíblemente" que modifican la intensidad de la emoción.
- **Interfaz Gráfica (GUI)**: Una ventana intuitiva creada con [Flet](https://flet.dev/) para interactuar con el programa.
- **Reportes HTML**: Genera un archivo `resultado.html` con el análisis visual, incluyendo colores dinámicos según el sentimiento.
- **Historial**: Guarda automáticamente todas las consultas en un archivo `historial.txt` con fecha y hora.

## 📁 Estructura del Proyecto

- `detector_emociones_reto.py`: El script principal del programa.
- `emociones.json`: Diccionario de palabras con sus respectivos valores emocionales (-2 a +2).
- `intensificadores.json`: Diccionario de palabras que amplifican o reducen la puntuación emocional.
- `historial.txt`: Registro de frases analizadas.
- `resultado.html`: Reporte visual generado tras cada análisis.

## 🛠️ Requisitos

Asegúrate de tener Python instalado y la librería `flet`:

```bash
pip install flet
```

## 💻 Cómo Usar

1. Ejecuta el programa:
   ```bash
   python detector_emociones_reto.py
   ```
2. Escribe cómo te sientes en el campo de texto.
3. Haz clic en el botón **Analizar**.
4. ¡Listo! Verás el resultado en la pantalla, se actualizará el historial y se abrirá (o actualizará) el reporte HTML.

## 🧠 ¿Cómo funciona?

El programa divide la frase en palabras y busca coincidencias en `emociones.json`. Si encuentra un intensificador del archivo `intensificadores.json` antes de una palabra emocional, aplica un multiplicador a la puntuación.

| Puntuación | Emoción | Color HTML |
| :--- | :--- | :--- |
| >= 2 | Muy Positivo 😁 | Verde claro |
| > 0 | Positivo 🙂 | Verde |
| 0 | Neutro 😐 | Gris |
| < 0 y > -2 | Negativo 🙁 | Naranja |
| <= -2 | Muy Negativo 😢 | Rojo |

---
*Desarrollado como reto de programación básico de Python.*
