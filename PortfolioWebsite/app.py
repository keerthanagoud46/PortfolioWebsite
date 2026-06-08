from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def create_database():
    conn = sqlite3.connect('portfolio.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS projects(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        description TEXT
    )
    ''')

    cursor.execute("SELECT COUNT(*) FROM projects")
    count = cursor.fetchone()[0]

    if count == 0:
        cursor.execute("""
        INSERT INTO projects(title, description)
        VALUES
        ('Personal Portfolio','A portfolio website using Flask'),
        ('Face Detection App','Detects faces using OpenCV'),
        ('Spam Detector','Classifies spam messages')
        """)

    conn.commit()
    conn.close()

@app.route('/')
def home():
    conn = sqlite3.connect('portfolio.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM projects")
    projects = cursor.fetchall()

    conn.close()

    return render_template(
        'index.html',
        name="Keerthana",
        skills=["Python", "Flask", "HTML", "CSS", "SQL"],
        projects=projects
    )

if __name__ == '__main__':
    create_database()
    app.run(debug=True)