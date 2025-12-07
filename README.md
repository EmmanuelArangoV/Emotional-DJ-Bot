# 🎧 Emotional AI DJ Bot (Versión Web Local)

## Descripción General

Emotional AI DJ es un **agente inteligente reactivo** que analiza cómo te sientes (texto en español) y recomienda una canción de **Spotify** acorde a tu emoción.  
Esta versión está construida como una **aplicación web modular** con:

- Backend en Python (Flask + agente de IA)
- Frontend en HTML + CSS + JavaScript
- Integración real con la API de Spotify

---

## 🧱 Estructura del Proyecto

Emotional-DJ-Bot/  
├── app.py # Servidor Flask (rutas y API REST)  
├── agent.py # Lógica del agente emocional + Spotify  
├── templates/  
│ └── index.html # Interfaz web (vista principal)  
└── static/  
├── css/  
│ └── style.css # Estilos (tema tipo Spotify, fuente Poppins)  
└── js/  
└── script.js # Lógica del frontend (fetch API, render de resultados)  

---

## ⚙️ Tecnologías Utilizadas

- **Python 3.8+**
- **Flask** – servidor web y motor de plantillas
- **TextBlob** – análisis de polaridad (sentimiento general)
- **NRCLex** – detección de emociones específicas (joy, fear, anger, etc.) [web:97][web:98]
- **deep-translator** – traducción automático Español → Inglés [web:150][web:154]
- **Spotipy** – cliente Python para la API de Spotify [web:34][web:39]
- **HTML + CSS + JavaScript** – interfaz de usuario

---

## 🔑 Configuración de Spotify

1. Entra a [Spotify Developer Dashboard](https://developer.spotify.com/dashboard) [web:48].
2. Crea una nueva **App**.
3. Copia tu **Client ID** y **Client Secret**.
4. En **Redirect URI** agrega cualquier URL válida (ej: `http://localhost:8080`) y guarda.
5. En `agent.py` reemplaza:

    CLIENT_ID = 'TU_CLIENT_ID_AQUI'  
    CLIENT_SECRET = 'TU_CLIENT_SECRET_AQUI'

---

## 📦 Instalación y Ejecución

En la carpeta raíz del proyecto:

1. (Opcional) Crear entorno virtual
python -m venv .venv

2. Instalar dependencias
pip install flask textblob nrclex deep-translator spotipy

3. (Opcional) Descargar recursos de TextBlob
python -m textblob.download_corpora

4. Ejecutar servidor
python app.py

Luego abre en tu navegador:

http://localhost:5000  

---

## 🧠 Arquitectura del Agente

**Flujo lógico:**

1. El usuario escribe cómo se siente en el textarea de `index.html`.
2. `script.js` envía el texto a `POST /api/recommend` usando `fetch`.
3. `app.py` recibe la petición y llama a `get_recommendation()` en `agent.py`.
4. `agent.py`:
   - Traduce el texto a inglés con `GoogleTranslator` (deep-translator).
   - Analiza emociones con **NRCLex** (joy, sadness, fear, anger, etc.) [web:97][web:98].
   - Usa **TextBlob** como respaldo para polaridad (positivo / negativo / neutral) [web:117][web:120].
   - Mapea la emoción a un “mood musical” (ej: `Romantic love songs`, `Heavy metal rock`, `Calm ambient`).
   - Busca una canción en Spotify con **Spotipy** y selecciona una al azar.
   - Devuelve un JSON con: emoción, mensaje emocional, nombre de la canción, artista, portada y link de Spotify.
5. `script.js` recibe el JSON y actualiza la UI:
   - Muestra el mensaje emocional (“Un abrazo musical. 🌧️”).
   - Muestra tarjeta con carátula, título, artista y botón “Escuchar en Spotify”.
   - Cambia colores según la emoción (amor, ira, miedo, tristeza, alegría, etc.).

---

## 🎼 Ejemplos de Comportamiento

| Texto de entrada                            | Emoción detectada (NRCLex/Polaridad) | Mood musical (query Spotify)      | Tipo de música        |
|--------------------------------------------|--------------------------------------|-----------------------------------|-----------------------|
| "Estoy enamorado de mi mejor amiga"        | love / joy                           | `Romantic love songs`             | Baladas románticas    |
| "Odio mi trabajo, estoy furioso"           | anger                                | `Heavy metal rock`                | Rock/metal intenso    |
| "Tengo miedo del examen de mañana"        | fear                                 | `Calm ambient`                    | Ambient relajante     |
| "Me siento triste y solo"                  | sadness                              | `Sad indie acoustic`              | Indie melancólico     |
| "Hoy fue un día increíble y feliz"         | joy / positivo                       | `Happy pop dance`                 | Pop/dance alegre      |
| "Todo está más o menos normal"             | neutral                              | `Focus instrumental`              | Lo-fi / instrumental  |

---

## 🎨 Interfaz de Usuario

- Layout centrado y simple.
- Tema oscuro tipo Spotify (`bg` casi negro, tarjetas gris oscuro, acento verde).
- Fuente **Poppins** importada con `@import` desde Google Fonts.
- Tarjeta de resultado con:
  - Mensaje emocional arriba.
  - Carátula a la izquierda, texto a la derecha.
  - Botón verde “Escuchar en Spotify” a ancho completo.

---

## ✅ Características Cumplidas

- Agente reactivo: **Texto → Análisis → Acción (música)**.
- Soporte para **español** con traducción interna.
- Análisis híbrido: **NRCLex + TextBlob**.
- Integración real con **Spotify Web API** mediante Spotipy.
- Arquitectura **modular** (separa UI, servidor y lógica de IA).
- Interfaz agradable y clara para demostración en clase.

---

## 📄 Notas

- Respeta las políticas de uso de la API de Spotify (solo lectura, sin datos privados del usuario).


