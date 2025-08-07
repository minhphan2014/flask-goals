from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)
GOALS_FILE = 'goals.json'

# Tải mục tiêu từ file
def load_goals():
    if not os.path.exists(GOALS_FILE):
        return []
    with open(GOALS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

# Lưu mục tiêu vào file
def save_goals(goals):
    with open(GOALS_FILE, 'w', encoding='utf-8') as f:
        json.dump(goals, f, ensure_ascii=False, indent=2)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add', methods=['POST'])
def add():
    content = request.form['content']
    date = request.form['date']
    goals = load_goals()
    goals.append({"content": content, "date": date})
    save_goals(goals)
    return redirect('/list')

@app.route('/list')
def list_goals():
    goals = load_goals()
    return render_template('list.html', goals=goals)

if __name__ == '__main__':
    app.run(debug=True)
