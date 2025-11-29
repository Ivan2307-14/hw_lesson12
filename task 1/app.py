from flask import Flask, request, url_for, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/countries')
def countries():
    country = [
        "Warsaw - Poland",
        "Madrid - Spain",
        "Kharkiv - Ukraine",
        "Paris - France",
        "Vien - Austria"
    ]
    return render_template('countries.html', country=country)

@app.route('/cont', methods=['GET', 'POST'])
def contact():
    message_sent = False

    if request.method == 'POST':
        name = request.form.get('name')
        msg = request.form.get('message')
        message_sent = True

    return render_template('cont.html', message_sent=message_sent)

if __name__ == '__main__':
    app.run(debug=True)