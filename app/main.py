import os
from fastapi import FastAPI, Request
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters
import os
from dotenv import load_dotenv

load_dotenv()

from app.ai import generar_respuesta, extraer_datos
from app.db import guardar_lead


import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

app = FastAPI()
telegram_app = Application.builder().token(TOKEN).build()

conversaciones = {}
leads_guardados = set()


def ya_busca_propiedad(datos, texto):
    t = texto.lower()
    return (
        datos.get("zona", "").strip() != ""
        or "busco" in t
        or "depa" in t
        or "departamento" in t
        or "casa" in t
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    user_id = update.message.from_user.id
    text = update.message.text

    if user_id not in conversaciones:
        conversaciones[user_id] = []

    conversaciones[user_id].append({
        "role": "cliente",
        "content": text
    })

    datos = extraer_datos(conversaciones[user_id])

    if user_id not in leads_guardados and ya_busca_propiedad(datos, text):
        guardar_lead(user_id, datos)
        leads_guardados.add(user_id)

    if ya_busca_propiedad(datos, text) and not datos.get("telefono", "").strip():
        try:
            respuesta = "Perfecto. ¿Me compartes tu número para enviarte opciones y que un asesor te contacte?"
        except Exception as e:
            logger.error(f"Error Gemini: {e}")
            respuesta = "Hubo un problema procesando tu mensaje."
    else:
        historial_reciente = conversaciones[user_id][-10:]
        try:
            respuesta = generar_respuesta(historial_reciente)
        except Exception as e:
            logger.error(f"Error Gemini: {e}")
            respuesta = "Hubo un problema procesando tu mensaje."

    conversaciones[user_id].append({
        "role": "asesor",
        "content": respuesta
    })

    await update.message.reply_text(respuesta)


telegram_app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))


@app.on_event("startup")
async def startup():
    await telegram_app.initialize()
    await telegram_app.start()


@app.on_event("shutdown")
async def shutdown():
    await telegram_app.stop()
    await telegram_app.shutdown()


@app.get("/")
async def root():
    return {"status": "ok"}


@app.post("/webhook")
async def webhook(request: Request):
    data = await request.json()
    
    logger.info(f"Update recibido: {data}")

    update = Update.de_json(data, telegram_app.bot)
    await telegram_app.process_update(update)

    return {"ok": True}