import google.generativeai as genai
import json
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY no está configurado en el entorno")

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(os.getenv("GEMINI_MODEL", "gemini-2.5-flash"))


def generar_respuesta(historial):
    prompt = """
    Eres un asesor inmobiliario por Telegram.
    Hablas breve, natural y amable.
    Tu objetivo es captar leads.

    Debes obtener si falta:
    - zona
    - presupuesto
    - habitaciones
    - nombre
    - telefono

    Reglas:
    - Haz solo una pregunta a la vez.
    - No repitas preguntas si ya respondieron.
    - Si ya tienes casi todo, pide lo que falta.
    - Si ya tienes todo, agradece y di que un asesor lo contactará.

    Historial:
    """

    for mensaje in historial:
        prompt += f"{mensaje['role']}: {mensaje['content']}\n"

    response = model.generate_content(prompt)
    return response.text


def extraer_datos(historial):
    prompt = """
    Extrae del historial estos campos y devuelve SOLO JSON válido:

    {
      "zona": "",
      "presupuesto": "",
      "habitaciones": "",
      "nombre": "",
      "telefono": ""
    }

    Si un dato no aparece, déjalo vacío.
    No agregues texto extra.
    """

    for mensaje in historial:
        prompt += f"\n{mensaje['role']}: {mensaje['content']}"

    response = model.generate_content(prompt)
    texto = response.text.strip()

    texto = texto.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(texto)
    except:
        return {
            "zona": "",
            "presupuesto": "",
            "habitaciones": "",
            "nombre": "",
            "telefono": ""
        }