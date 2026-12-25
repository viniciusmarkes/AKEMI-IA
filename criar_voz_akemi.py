"""Cria uma persona vocal própria (Voice Design), sem clonar uma pessoa real."""
import base64
from pathlib import Path
from dotenv import load_dotenv
from google import genai
import os

BASE = Path(__file__).resolve().parent
load_dotenv(BASE / ".env")
api_key = os.environ.get("GEMINI_API_KEY", "").strip()
if not api_key:
    raise SystemExit("Configure GEMINI_API_KEY em DESKTOP/.env primeiro.")
client = genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})
print("Criando uma voz original da Akemi no seu projeto Gemini...")
voice = client.voices.create(
    store=True,
    voice={
        "model": "gemini-3.8-flash-tts",
        "type": "prompted",
        "display_name": "Akemi — voz original pt-BR",
        "gender": "female",
        "language_code": "pt-BR",
        "prompted": {"input": "Voz feminina original em português brasileiro, adulta, calorosa e natural. Timbre médio levemente aveludado, articulação clara, ritmo conversacional, presença inteligente, confiante e gentil; sotaque brasileiro neutro, sem imitar ou reproduzir a voz de qualquer pessoa real."},
    },
)
voice_id = str(voice.id)
if not voice_id.startswith("voice_"):
    raise SystemExit("O serviço não retornou um identificador de voz válido.")
(BASE / ".akemi_voice_id").write_text(voice_id, encoding="utf-8")
sample = getattr(voice, "sample_audio", None)
sample_data = getattr(sample, "data", None) if sample else None
if sample_data:
    (BASE / "akemi_voice_preview.wav").write_bytes(base64.b64decode(sample_data))
print("Voz original criada e configurada. O identificador fica salvo localmente em .akemi_voice_id.")
print("Amostra salva como akemi_voice_preview.wav; abra para conferir.")
