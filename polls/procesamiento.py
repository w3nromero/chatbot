from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

from google import genai


async def procesar_mensaje(mensaje):
    #Usa gemini api para procesar el texto.
    client = genai.Client(api_key="____")

    start = time.perf_counter()

    modelo = "gemini-3-flash-preview"
    #modelo = "gemini-2.5-flash"
    response = client.models.generate_content(
                model = modelo,
                contents=mensaje,
            )

    end = time.perf_counter()

    print(f"Execution time: {end - start} seconds")

    return response.text
