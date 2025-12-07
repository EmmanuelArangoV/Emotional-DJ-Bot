// Elementos del DOM
const emotionForm = document.getElementById('emotionForm');
const userInput = document.getElementById('userInput');
const resultContainer = document.getElementById('resultContainer');
const emptyState = document.getElementById('emptyState');
const errorMessage = document.getElementById('errorMessage');
const errorText = document.getElementById('errorText');
const successResult = document.getElementById('successResult');
const emotionText = document.getElementById('emotionText');
const trackCover = document.getElementById('trackCover');
const trackName = document.getElementById('trackName');
const trackArtist = document.getElementById('trackArtist');
const spotifyLink = document.getElementById('spotifyLink');
const loader = document.getElementById('loader');

// Event Listeners
emotionForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const text = userInput.value.trim();

    if (!text) {
        showError('Por favor, escribe algo...');
        return;
    }

    await getRecommendation(text);
});

// Función para obtener recomendación
async function getRecommendation(text) {
    // Mostrar loader
    loader.classList.remove('hidden');

    try {
        const response = await fetch('/api/recommend', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text: text })
        });

        const data = await response.json();

        if (data.error) {
            showError(data.error);
        } else if (data.success) {
            showSuccess(data);
        }
    } catch (error) {
        showError('Error en la conexión. Intenta de nuevo.');
        console.error(error);
    } finally {
        loader.classList.add('hidden');
    }
}

// Función para mostrar error
function showError(message) {
    errorText.textContent = message;
    errorMessage.classList.remove('hidden');
    successResult.classList.add('hidden');
    resultContainer.classList.remove('hidden');
}

// Función para mostrar éxito
function showSuccess(data) {
    emotionText.textContent = data.message;
    trackName.textContent = data.track_name;
    trackArtist.textContent = data.artist;
    trackCover.src = data.cover;
    trackCover.alt = data.track_name;
    spotifyLink.href = data.url;

    // Cambiar color de fondo según emoción
    updateEmotionColor(data.emotion);

    errorMessage.classList.add('hidden');
    successResult.classList.remove('hidden');
    resultContainer.classList.remove('hidden');
}

// Función para cambiar color según emoción
function updateEmotionColor(emotion) {
    const emotionMessageDiv = document.querySelector('.emotion-message');
    const successCardDiv = document.getElementById('successResult');

    const colors = {
        'love': { bg: 'rgba(255, 107, 157, 0.1)', border: '#ff6b9d' },
        'anger': { bg: 'rgba(255, 68, 68, 0.1)', border: '#ff4444' },
        'fear': { bg: 'rgba(107, 91, 255, 0.1)', border: '#6b5bff' },
        'surprise': { bg: 'rgba(255, 215, 0, 0.1)', border: '#ffd700' },
        'sadness': { bg: 'rgba(74, 144, 226, 0.1)', border: '#4a90e2' },
        'joy': { bg: 'rgba(255, 165, 0, 0.1)', border: '#ffa500' },
        'positive': { bg: 'rgba(102, 187, 106, 0.1)', border: '#66bb6a' },
        'negative': { bg: 'rgba(239, 83, 80, 0.1)', border: '#ef5350' },
        'neutral': { bg: 'rgba(158, 158, 158, 0.1)', border: '#9e9e9e' }
    };

    const color = colors[emotion] || colors['neutral'];
    emotionMessageDiv.style.background = color.bg;
    emotionMessageDiv.style.borderLeftColor = color.border;
}

// Limpiar input en foco
userInput.addEventListener('focus', () => {
    emptyState.classList.remove('hidden');
});

// Validar input
userInput.addEventListener('input', () => {
    if (userInput.value.trim().length > 0) {
        emotionForm.querySelector('button').disabled = false;
    } else {
        emotionForm.querySelector('button').disabled = true;
    }
});

console.log('✅ Script cargado correctamente');