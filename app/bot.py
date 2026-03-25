from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from ai import generar_respuesta, extraer_datos
from db import guardar_lead
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("TELEGRAM_BOT_TOKEN no está configurado en el entorno")

conversaciones = {}
leads_guardados = set()


def lead_completo(datos):
    campos_requeridos = ["zona", "presupuesto", "habitaciones", "nombre", "telefono"]
    return all(datos.get(campo, "").strip() for campo in campos_requeridos)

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
    user_id = update.message.from_user.id
    text = update.message.text

    if user_id not in conversaciones:
        conversaciones[user_id] = []

    conversaciones[user_id].append({
        "role": "cliente",
        "content": text
    })

    datos = extraer_datos(conversaciones[user_id])

    # Guardado parcial desde temprano
    if user_id not in leads_guardados and ya_busca_propiedad(datos, text):
        guardar_lead(user_id, datos)
        leads_guardados.add(user_id)

    # Si ya entendimos intención y aún no hay teléfono, priorizar pedirlo
    if ya_busca_propiedad(datos, text) and not datos.get("telefono", "").strip():
        respuesta = "Perfecto. ¿Me compartes tu número para enviarte opciones y que un asesor te contacte?"
    else:
        historial_reciente = conversaciones[user_id][-10:]
        respuesta = generar_respuesta(historial_reciente)

    conversaciones[user_id].append({
        "role": "asesor",
        "content": respuesta
    })

    await update.message.reply_text(respuesta)


app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
app.run_polling()