from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)

# Create table if not exists
def init_db():
    conn = sqlite3.connect('students.db')
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        enrollment TEXT UNIQUE,
        name TEXT,
        email TEXT,
        course TEXT,
        phone TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/submit', methods=['POST'])
def submit():
    enrollment = request.form['enrollment']
    name = request.form['name']
    email = request.form['email']
    course = request.form['course']
    phone = request.form['phone']

    conn = sqlite3.connect('students.db')
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO students
        (enrollment, name, email, course, phone)
        VALUES (?, ?, ?, ?, ?)
    """, (enrollment, name, email, course, phone))

    conn.commit()
    conn.close()

    return redirect('/view')


@app.route('/view')
def view():
    conn = sqlite3.connect('students.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")
    students = cur.fetchall()

    conn.close()

    return render_template('view.html', students=students)


@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect('students.db')
    cur = conn.cursor()

    cur.execute("DELETE FROM students WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect('/view')


@app.route('/update/<int:id>')
def update(id):
    conn = sqlite3.connect('students.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM students WHERE id=?", (id,))
    student = cur.fetchone()

    conn.close()

    return render_template('update.html', student=student)


@app.route('/edit/<int:id>', methods=['POST'])
def edit(id):
    enrollment = request.form['enrollment']
    name = request.form['name']
    email = request.form['email']
    course = request.form['course']
    phone = request.form['phone']

    conn = sqlite3.connect('students.db')
    cur = conn.cursor()

    cur.execute("""
        UPDATE students
        SET enrollment=?, name=?, email=?, course=?, phone=?
        WHERE id=?
    """, (enrollment, name, email, course, phone, id))

    conn.commit()
    conn.close()

    return redirect('/view')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))