# Bot Inmobiliario - Telegram Lead Capture 🏠

Bot de Telegram inteligente que actúa como asesor inmobiliario automatizado para captar leads de personas interesadas en comprar o alquilar propiedades.

## ✨ Características

- **Conversación Natural**: Respuestas generadas con IA (Google Gemini)
- **Extracción de Datos**: Captura automática de información del usuario:
  - Zona de interés
  - Presupuesto
  - Cantidad de habitaciones
  - Nombre
  - Teléfono
- **Persistencia**: Almacena leads en JSON (`leads.json`)
- **Priorización Inteligente**: Solicita teléfono apenas detecta intención de compra
- **Prevención de Duplicados**: No guarda el mismo lead dos veces

## 🚀 Instalación

### Requisitos previos
- Python 3.8+
- pip

### Pasos

1. **Clonar el repositorio**
```bash
git clone <tu-repositorio>
cd bot-tl-ia
```

2. **Crear entorno virtual** (recomendado)
```bash
python -m venv venv
venv\Scripts\activate  # En Windows
source venv/bin/activate  # En Linux/Mac
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar variables de entorno**
   - Crea un archivo `.env` (o usa `.env.local`) en el directorio raíz
   - Copia el contenido de `.env.example` y completa tus credenciales:
     - `TELEGRAM_BOT_TOKEN`
     - `GEMINI_API_KEY`

5. **No subir credenciales al repositorio**
   - El `.gitignore` ya excluye `.env` y `leads.json`

## 🛠️ Arrancar en modo local

### Ejecutar el bot de Telegram (polling)
```bash
python app/bot.py
```

### Ejecutar la API FastAPI de salud
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 📂 Estructura del Proyecto

```
bot-tl-ia/
├── app/
│   ├── bot.py          # Lógica principal del bot
│   ├── ai.py           # Integración con Google Gemini
│   ├── db.py           # Persistencia de datos (JSON)
│   ├── main.py         # API FastAPI (verificación)
│   └── __pycache__/
├── leads.json          # Database de leads (generado)
├── requirements.txt    # Dependencias
├── .gitignore          # Archivos ignorados
└── README.md           # Este archivo
```

## 🔧 Uso

### Ejecutar el bot
```bash
python app/bot.py
```

El bot iniciará polling de Telegram y esperará mensajes.

### Ejecutar la API
```bash
uvicorn app.main:app --reload
```

La API estará disponible en `http://localhost:8000`

## 📊 Flujo de Conversación

```
Usuario: Hola, busco un departamento
    ↓
Bot: Extrae que busca propiedad
    ↓
Bot: ¿Qué zona te interesa?
    ↓
Usuario: Centro, presupuesto 500k, 2 habitaciones
    ↓
Bot: ¿Me compartes tu nombre?
    ↓
Usuario: Diego
    ↓
Bot: ¿Tu teléfono? (prioritario)
    ↓
Usuario: 1234567890
    ↓
Bot: Lead guardado ✓ - "Un asesor te contactará"
```

## 💾 Formato de Leads

Los leads se guardan en `leads.json`:

```json
[
  {
    "user_id": 123456789,
    "zona": "Centro",
    "presupuesto": "500000",
    "habitaciones": "2",
    "nombre": "Diego",
    "telefono": "1234567890"
  }
]
```

## 🔑 Credenciales Necesarias

### Telegram Bot Token
1. Crea un bot con [@BotFather](https://t.me/botfather) en Telegram
2. Obtén el token y reemplázalo en `app/bot.py`

### Google Gemini API Key
1. Ve a [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Crea una API key
3. Reemplázala en `app/ai.py`

⚠️ **IMPORTANTE**: No subas las credenciales al repositorio. Usa variables de entorno o archivos `.env` locales.

## 📦 Dependencias

- `python-telegram-bot`: Cliente de Telegram
- `google-generativeai`: API de Google Gemini
- `fastapi`: Framework web ligero
- `uvicorn`: Servidor ASGI

## 🤝 Mejoras Futuras

- [ ] Soporte para múltiples idiomas
- [ ] Base de datos SQL (SQLite/PostgreSQL)
- [ ] Panel de administración web
- [ ] Integración con CRM
- [ ] Notificaciones por email
- [ ] Análisis de leads
- [ ] Variables de entorno (.env)

## 📝 Notas

- El bot usa `filters.TEXT & ~filters.COMMAND` para procesar solo mensajes de texto
- El historial se mantiene en memoria (se pierde al reiniciar)
- Los leads se guardan apenas se detecta intención de compra (no espera completitud)

## 📄 Licencia

Este proyecto es de uso privado. Adaptlo a tus necesidades.

---

**¿Preguntas o issues?** Abre una issue en el repositorio.
