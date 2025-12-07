from textblob import TextBlob
from deep_translator import GoogleTranslator
from nrclex import NRCLex
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import random

# --- TUS CREDENCIALES DE SPOTIFY ---
CLIENT_ID = '298919f085db4afa81b7405da25e3ea1'
CLIENT_SECRET = '17b45a4d748941c0961c62f06a4f499c'

try:
    auth_manager = SpotifyClientCredentials(client_id=CLIENT_ID, client_secret=CLIENT_SECRET)
    sp = spotipy.Spotify(auth_manager=auth_manager)
except Exception as e:
    print(f"Error Spotify: {e}")
    sp = None


def get_sentiment_mood(text):
    """Agente emocional mejorado con NRCLex + TextBlob"""

    # 1. TRADUCIR
    try:
        translated_text = GoogleTranslator(source='auto', target='en').translate(text)
        print(f"✓ Traducido: {translated_text}")
    except Exception as e:
        print(f"⚠️ Error traducción: {e}")
        translated_text = text

    # 2. DETECTAR EMOCIONES (NRCLex)
    try:
        emotion_analyzer = NRCLex(translated_text)
        top_emotions = emotion_analyzer.top_emotions
        detected_emotions = [e[0] for e in top_emotions if e[1] > 0]
        print(f"✓ Emociones: {detected_emotions}")
    except Exception as e:
        print(f"⚠️ Error NRCLex: {e}")
        detected_emotions = []

    # 3. LÓGICA DE EMOCIONES ESPECÍFICAS
    text_lower = translated_text.lower()

    # Amor
    if any(word in text_lower for word in ['love', 'crush', 'heart', 'adore', 'romantic']):
        return "Romantic love songs", "¡El amor está en el aire! ❤️", "love"

    # Ira
    if 'anger' in detected_emotions or any(word in text_lower for word in ['hate', 'angry', 'furious']):
        return "Heavy metal rock", "Siento mucha intensidad. 🔥 ¡Que fluya!", "anger"

    # Miedo/Ansiedad
    if 'fear' in detected_emotions or any(word in text_lower for word in ['scared', 'afraid', 'anxiety']):
        return "Calm ambient", "Hay ansiedad. 🛡️ Respira con esto.", "fear"

    # Sorpresa
    if 'surprise' in detected_emotions:
        return "Experimental electronic", "¡Sorpresa! ⚡", "surprise"

    # Tristeza
    if 'sadness' in detected_emotions or any(word in text_lower for word in ['sad', 'depressed', 'crying']):
        return "Sad indie acoustic", "Un abrazo musical. 🌧️", "sadness"

    # Alegría
    if 'joy' in detected_emotions or any(word in text_lower for word in ['happy', 'excited', 'amazing']):
        return "Happy pop dance", "¡Felicidad! 🕺", "joy"

    # 4. RESPALDO: POLARIDAD (TextBlob)
    try:
        blob = TextBlob(translated_text)
        polarity = blob.sentiment.polarity
        print(f"✓ Polaridad: {polarity}")
    except:
        polarity = 0

    if polarity > 0.3:
        return "Feel good energetic", "Día positivo. ☀️", "positive"
    elif polarity < -0.3:
        return "Melancholic piano", "Momento gris. 🎹", "negative"
    else:
        return "Focus instrumental", "Modo concentración. 🧠", "neutral"


def get_recommendation(user_text):
    """Función que el servidor Flask llamará"""
    if not user_text:
        return {"error": "Por favor, escribe algo..."}

    try:
        search_query, emotional_response, emotion_tag = get_sentiment_mood(user_text)
        print(f"Buscando: {search_query}")

        if sp is None:
            return {"error": "Error conectando con Spotify. Verifica credenciales."}

        results = sp.search(q=search_query, limit=10, type='track')
        tracks = results['tracks']['items']

        if not tracks:
            return {"error": f"No encontré música para '{search_query}'. Intenta de nuevo."}

        track = random.choice(tracks)
        track_name = track['name']
        artist = track['artists'][0]['name']
        cover = track['album']['images'][0]['url'] if track['album']['images'] else ''
        url = track['external_urls']['spotify']

        return {
            "success": True,
            "emotion": emotion_tag,
            "message": emotional_response,
            "track_name": track_name,
            "artist": artist,
            "cover": cover,
            "url": url
        }

    except Exception as e:
        return {"error": f"Error en el DJ Bot: {str(e)}"}