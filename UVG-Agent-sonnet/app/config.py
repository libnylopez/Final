from app.settings import settings

# --- Configuración de Nuclia ---
NUCLIA_API_BASE = settings.NUCLIA_API_BASE
KB = settings.KB
NUCLIA_TOKEN = settings.NUCLIA_TOKEN

# --- CORRECCIÓN ---
# Este es el encabezado correcto para autenticarse con Nuclia.
# Nuclia usa "Authorization: Bearer <token>", no "x-api-key".
HEADERS = {
    "Authorization": f"Bearer {NUCLIA_TOKEN.strip()}",
    "Content-Type": "application/json"
}

# --- Configuración de Anthropic (Claude) ---
ANTHROPIC_KEY = settings.ANTHROPIC_KEY
CLAUDE_MODEL = settings.CLAUDE_MODEL
INSTRUCTIONS = settings.INSTRUCTIONS
