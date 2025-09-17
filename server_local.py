# server.py
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import json

# --- Inicialización ---
app = FastAPI()

print("📥 Cargando modelo...")
model = SentenceTransformer("Antrugos/namuywam-es-embeddings")
print("Modelo cargado correctamente ✅")

# Cargar embeddings y textos locales
namuywam_embeddings = np.load("gum_embeddings.npy")
espanol_embeddings = np.load("es_embeddings.npy")

with open("gum_texts.json", "r", encoding="utf-8") as f:
    namuywam_texts = json.load(f)

with open("es_texts.json", "r", encoding="utf-8") as f:
    espanol_texts = json.load(f)

print("✅ Archivos cargados.")

# --- Modelos de entrada ---
class InputPhrase(BaseModel):
    text: str

THRESHOLD = 0.5  # confianza mínima

# --- Endpoint principal ---
@app.post("/translate")
def translate(input_data: InputPhrase):
    phrase = input_data.text

    # Generar embedding
    input_embedding = model.encode([phrase])

    # --- Comparar contra Namuy-wam ---
    sims_gum = cosine_similarity(input_embedding, namuywam_embeddings)[0]
    best_idx_gum = np.argmax(sims_gum)
    best_sim_gum = sims_gum[best_idx_gum]

    # --- Comparar contra Español ---
    sims_es = cosine_similarity(input_embedding, espanol_embeddings)[0]
    best_idx_es = np.argmax(sims_es)
    best_sim_es = sims_es[best_idx_es]

    # --- Decidir la dirección ---
    if best_sim_gum >= best_sim_es:
        # Frase en Namuy-wam → traducir a Español
        translation = espanol_texts[best_idx_gum]
        confidence = best_sim_gum
        direction = "namuywam-es"
    else:
        # Frase en Español → traducir a Namuy-wam
        translation = namuywam_texts[best_idx_es]
        confidence = best_sim_es
        direction = "es-namuywam"

    # --- Aplicar umbral ---
    if confidence < THRESHOLD:
        return {
            "input": phrase,
            "translation": None,
            "confidence": float(confidence),
            "direction": direction,
            "message": "⚠️ No encontré una traducción confiable. Intenta con otra palabra o frase."
        }

    return {
        "input": phrase,
        "translation": translation,
        "confidence": float(confidence),
        "direction": direction
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
