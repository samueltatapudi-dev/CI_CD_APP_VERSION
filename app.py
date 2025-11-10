import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev')

# In-memory categorized log
workouts = {"Warm-up": [], "Workout": [], "Cool-down": []}


@app.route('/')
def index():
    total = sum(entry['duration'] for sessions in workouts.values() for entry in sessions)
    return render_template('index.html', workouts=workouts, total=total, categories=list(workouts.keys()))


@app.route('/add', methods=['POST'])
def add():
    category = request.form.get('category', 'Workout')
    exercise = request.form.get('exercise', '').strip()
    duration = request.form.get('duration', '').strip()
    if not exercise or not duration or category not in workouts:
        return redirect(url_for('index'))
    try:
        d = int(duration)
    except ValueError:
        return redirect(url_for('index'))
    workouts[category].append({
        'exercise': exercise,
        'duration': d,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    })
    return redirect(url_for('index'))


@app.route('/summary')
def summary():
    total = sum(entry['duration'] for sessions in workouts.values() for entry in sessions)
    if total < 30:
        msg = "Good start! Keep moving!"
    elif total < 60:
        msg = "Nice effort! You're building consistency!"
    else:
        msg = "Excellent dedication! Keep up the great work!"
    return render_template('summary.html', workouts=workouts, total=total, message=msg)


@app.route('/clear', methods=['POST'])
def clear():
    for k in workouts:
        workouts[k].clear()
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)

