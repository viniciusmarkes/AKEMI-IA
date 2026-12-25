"""Cria e armazena uma voz sintética original da AKEMI usando Gemini Voice Design.

Requer Google Cloud/Vertex AI habilitado, projeto com acesso ao recurso em Preview
e Application Default Credentials configuradas. Não usa nem clona voz de pessoa real.
"""
import base64
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

BASE = Path(__file__).resolve().parent
load_dotenv(BASE / ".env")

project_id = os.getenv("GOOGLE_CLOUD_PROJECT", "").strip()
if not project_id:
    raise SystemExit(
        "Falta GOOGLE_CLOUD_PROJECT no arquivo .env. "
        "Informe o ID do projeto Google Cloud."
    )

# A Voices API para vozes personalizadas usa Vertex AI na localização global.
client = genai.Client(
    enterprise=True,
    project=project_id,
    location="global",
)

print("Criando a voz feminina original da AKEMI...")
voice = client.voices.create(
    store=True,
    voice={
        "type": "VOICE_TYPE_PROMPTED",
        "display_name": "AKEMI — voz original pt-BR",
        "gender": "female",
        "language_code": "pt-BR",
        "prompted": {
            "input": (
                "Voz feminina original adulta, em português brasileiro neutro. "
                "Timbre médio levemente aveludado, caloroso e natural; articulação "
                "clara, ritmo conversacional fluido, entonação expressiva sem exagero. "
                "Personalidade vocal inteligente, confiante, gentil e acolhedora. "
                "Pronúncia brasileira natural. Não imitar nenhuma pessoa real."
            )
        },
    },
    timeout=60,
)

voice_id = str(voice.id or "").strip()
if not voice_id.startswith("voice_"):
    raise SystemExit("A API não retornou um identificador voice_ válido.")

# Salva apenas o identificador; nunca grava credenciais no arquivo.
(BASE / ".akemi_voice_id").write_text(voice_id, encoding="utf-8")

sample = getattr(voice, "sample_audio", None)
sample_data = getattr(sample, "data", None) if sample else None
mime_type = getattr(sample, "mime_type", "") if sample else ""

if sample_data:
    # O SDK normalmente entrega os bytes já decodificados.
    if isinstance(sample_data, str):
        audio_bytes = base64.b64decode(sample_data)
    else:
        audio_bytes = bytes(sample_data)

    suffix = ".wav" if "wav" in mime_type.lower() or audio_bytes[:4] == b"RIFF" else ".pcm"
    sample_path = BASE / f"akemi_voice_preview{suffix}"
    sample_path.write_bytes(audio_bytes)
    print(f"Amostra salva em: {sample_path.name}")
else:
    print("A API não retornou amostra de áudio nesta resposta.")

print("\nVOZ CRIADA COM SUCESSO.")
print(f"Identificador salvo em: {BASE / '.akemi_voice_id'}")
print("Guarde esse identificador e não publique credenciais do Google Cloud.")
