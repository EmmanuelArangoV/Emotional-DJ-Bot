from flask import Flask, render_template, request, jsonify
from agent import get_recommendation

app = Flask(__name__)


@app.route('/')
def index():
    """Renderiza la página principal"""
    return render_template('index.html')


@app.route('/api/recommend', methods=['POST'])
def recommend():
    """Endpoint API que recibe el texto y retorna recomendación"""
    data = request.get_json()
    user_text = data.get('text', '').strip()

    result = get_recommendation(user_text)
    return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True, port=5000)