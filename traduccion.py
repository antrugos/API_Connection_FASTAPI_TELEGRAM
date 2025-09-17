import numpy as np
import requests
import json
from sklearn.metrics.pairwise import cosine_similarity
import os
from dotenv import load_dotenv

# --- Configuración del Endpoint de Hugging Face ---
# Este es el único endpoint que necesitas, para generar embeddings de las frases nuevas
load_dotenv()
API_URL = os.getenv("API_URL")
HF_TOKEN = os.getenv("HF_TOKEN") 

headers = {
    "Authorization": f"Bearer {HF_TOKEN}",
    "Content-Type": "application/json"
}

# --- Carga de los Datos Pre-procesados ---
try:
    # Cargar los embeddings de Namuy-wam y Español desde los archivos .npy
    namuywam_embeddings = np.load('gum_embeddings.npy')
    espanol_embeddings = np.load('es_embeddings.npy')
    
    # Cargar los textos originales desde los archivos .json
    with open('gum_texts.json', 'r', encoding='utf-8') as f:
        namuywam_texts = json.load(f)
    with open('es_texts.json', 'r', encoding='utf-8') as f:
        espanol_texts = json.load(f)
        
    print("Embeddings y textos originales cargados exitosamente desde archivos locales.")

except FileNotFoundError:
    print("Error: Asegúrate de que los archivos .npy y .json estén en el mismo directorio.")
    exit()

# --- Función Principal de Traducción ---
def translate_with_similarity(input_phrase):
    """
    Traduce una frase buscando la coincidencia más cercana en los embeddings del corpus.
    """
    try:
        # Generar el embedding para la frase de entrada usando la API de Hugging Face
        payload = {"inputs": [input_phrase]}
        response = requests.post(API_URL, headers=headers, json=payload, timeout=60)
        response.raise_for_status()
        input_embedding = np.array(response.json()[0]).reshape(1, -1)
        
        # Calcular la similitud de coseno con todos los embeddings de Namuy-wam
        similarities = cosine_similarity(input_embedding, namuywam_embeddings)[0]
        
        # Encontrar el índice del embedding con la mayor similitud
        best_match_index = np.argmax(similarities)
        
        # Devolver la traducción asociada
        translation = espanol_texts[best_match_index]
        confidence = similarities[best_match_index]
        
        return translation, confidence
        
    except requests.exceptions.RequestException as e:
        print(f"Error al traducir la frase: {e}")
        return "No se pudo realizar la traducción. Inténtalo de nuevo.", 0

# --- Ejemplo de Uso ---
print("\n--- Probando el traductor ---")
phrase_to_translate = "ka watirru"
translation, confidence = translate_with_similarity(phrase_to_translate)
print(f"Frase de entrada: '{phrase_to_translate}'")
print(f"Traducción encontrada: '{translation}' (Confianza: {confidence:.2f})")

phrase_to_translate_2 = "kainu"
translation_2, confidence_2 = translate_with_similarity(phrase_to_translate_2)
print(f"\nFrase de entrada: '{phrase_to_translate_2}'")
print(f"Traducción encontrada: '{translation_2}' (Confianza: {confidence_2:.2f})")