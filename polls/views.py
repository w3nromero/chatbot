import json
import asyncio
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt  # <--- The missing piece
from telegram import Bot, Update

from google import genai
import time

TOKEN = "8613430430:AAF9B-Emw12teer6A7ZgFI_fRyXdssACSeU"
bot = Bot(token=TOKEN)

@csrf_exempt
async def telegram_webhook(request):
    if request.method != "POST":
        return HttpResponse(status=405)

    try:
        data = json.loads(request.body.decode("utf-8"))
        update = Update.de_json(data, bot)

        if update.message and update.message.text:
            chat_id = update.message.chat_id
            texto_usuario = update.message.text

            # Move logic to a sync-to-async wrapper if necessary, 
            # but for now, we'll keep it simple:
            respuesta = procesar_mensaje(texto_usuario)

            await bot.send_message(
                chat_id=chat_id, 
                text=respuesta
            )
            print(f"Respondido a {chat_id}")

        return HttpResponse("OK")
    
    except Exception as e:
        print(f"Error: {e}")
        return HttpResponse("Error", status=500)
    
    # REMOVED: finally block with bot.shutdown()

def procesar_mensaje(mensaje):
    #Usa gemini api para procesar el texto.
    client = genai.Client(api_key="AIzaSyC7ERBzdUCzXFbucSE4RzCWDkw4rI-JtNI")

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