import json
import os

DB_FILE = "leads.json"


def guardar_lead(user_id, datos):
    lead = {
        "user_id": user_id,
        "zona": datos.get("zona", ""),
        "presupuesto": datos.get("presupuesto", ""),
        "habitaciones": datos.get("habitaciones", ""),
        "nombre": datos.get("nombre", ""),
        "telefono": datos.get("telefono", "")
    }

    leads = []

    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            try:
                leads = json.load(f)
            except:
                leads = []

    leads.append(lead)

    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(leads, f, ensure_ascii=False, indent=2)