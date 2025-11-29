from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)

participants = []

@app.route('/')
def index():
    return redirect(url_for('event_register'))

@app.route('/event_register', methods=['GET', 'POST'])
def event_register():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        time_slot = request.form.get('time_slot', '')

        if not name or not email or time_slot not in ['morning', 'afternoon', 'evening']:
            flash('Всі поля мають бути заповнені!')
            return redirect(url_for('event_register'))

        participants.append({
            'name': name,
            'email': email,
            'time_slot': time_slot
        })
        return redirect(url_for('show_participants'))
    return render_template('reg.html')

@app.route('/participants')
def show_participants():
    return render_template('participants.html', participants=participants)

if __name__ == '__main__':
    app.run(debug=True)
