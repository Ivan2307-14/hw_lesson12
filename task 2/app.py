from flask import Flask, url_for, redirect, render_template, abort
import random

app = Flask(__name__)

films = {
    1: {"title": "Tenet", "description": "Подорож у часі через інверсію."},
    2: {"title": "Arrival", "description": "Контакт з прибульцями та мовою."},
    3: {"title": "Joker", "description": "Історія походження лиходія."},
    4: {"title": "Blade Runner 2049", "description": "Футуристичний світ андроїдів."},
    5: {"title": "Guardians of the Galaxy", "description": "Весела космічна команда героїв."}
}


@app.route('/')
def index():
    return render_template('index.html', films=films)

@app.route('/film/<int:id>')
def movie(id):
    film = films.get(id)
    if not film:
        abort(404)
    return render_template('film.html', film=film, id=id)

@app.route('/random')
def random_film():
    random_id = random.choice(list(films.keys()))
    return redirect(url_for('movie', id=random_id))

if __name__ == '__main__':
    app.run(debug=True)