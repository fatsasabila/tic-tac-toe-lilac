from flask import Flask, render_template, request, session, jsonify
from pathlib import Path

app = Flask(__name__)
app.secret_key = 'secret_key_lilac'

@app.route('/')
def index():
    # inisialisasi skor di session
    session.setdefault('wins', 0)
    session.setdefault('losses', 0)
    session.setdefault('draws', 0)
    return render_template('index.html', wins=session['wins'], losses=session['losses'], draws=session['draws'])

@app.route('/result', methods=['POST'])
def result():
    data = request.get_json() or {}
    res = data.get('result')  # 'win', 'lose', atau 'draw'
    if res == 'win':
        session['wins'] = session.get('wins', 0) + 1
    elif res == 'lose':
        session['losses'] = session.get('losses', 0) + 1
    elif res == 'draw':
        session['draws'] = session.get('draws', 0) + 1
    session.modified = True
    return jsonify(success=True, wins=session['wins'], losses=session['losses'], draws=session['draws'])

@app.route('/reset', methods=['POST'])
def reset():
    session['wins'] = 0
    session['losses'] = 0
    session['draws'] = 0
    session.modified = True
    return jsonify(success=True, wins=0, losses=0, draws=0)

if __name__ == '__main__':
    app.run(debug=True)