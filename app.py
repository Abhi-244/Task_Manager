from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)
DB = 'tasks.db'

# Create database and table automatically if not exist
if not os.path.exists(DB):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()
    print("Database and table created!")

def get_tasks():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT * FROM tasks")
    tasks = c.fetchall()
    conn.close()
    return tasks

@app.route('/')
def index():
    tasks = get_tasks()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    title = request.form['title']
    if title.strip() != "":
        conn = sqlite3.connect(DB)
        c = conn.cursor()
        c.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
        conn.commit()
        conn.close()
    return redirect('/')

@app.route('/delete/<int:id>')
def delete_task(id):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("DELETE FROM tasks WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/edit/<int:id>', methods=['POST'])
def edit_task(id):
    new_title = request.form['title']
    if new_title.strip() != "":
        conn = sqlite3.connect(DB)
        c = conn.cursor()
        c.execute("UPDATE tasks SET title=? WHERE id=?", (new_title, id))
        conn.commit()
        conn.close()
    return redirect('/')

@app.route('/toggle/<int:id>')
def toggle_task(id):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("UPDATE tasks SET completed = 1 - completed WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
