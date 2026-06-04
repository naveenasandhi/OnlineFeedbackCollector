from flask import Flask, render_template, request, redirect, url_for, session, send_file, jsonify
import sqlite3
import csv
from io import StringIO, BytesIO

app = Flask(__name__)
app.secret_key = "feedback_secret"

# Create Database Table
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS Feedback(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            rating INTEGER,
            comments TEXT,
            date_submitted TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()

init_db()


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():

    name = request.form['name']
    email = request.form['email']
    rating = request.form['rating']
    comments = request.form['comments']

    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute('''
        INSERT INTO Feedback(name,email,rating,comments)
        VALUES(?,?,?,?)
    ''', (name, email, rating, comments))

    conn.commit()
    conn.close()

    return redirect('/')


# Admin Login
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        if username == "admin" and password == "admin123":
            session['admin'] = True
            return redirect('/admin-dashboard')

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')


@app.route('/admin-dashboard')
def admin_dashboard():

    if not session.get('admin'):
        return redirect('/login')

    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute("SELECT * FROM Feedback")
    feedbacks = c.fetchall()

    c.execute("SELECT COUNT(*) FROM Feedback")
    total = c.fetchone()[0]

    c.execute("SELECT AVG(rating) FROM Feedback")
    avg_rating = c.fetchone()[0]

    c.execute("""
        SELECT rating, COUNT(*)
        FROM Feedback
        GROUP BY rating
        ORDER BY rating
    """)

    ratings = c.fetchall()

    conn.close()

    labels = [str(row[0]) for row in ratings]
    values = [row[1] for row in ratings]

    return render_template(
        'admin.html',
        feedbacks=feedbacks,
        total=total,
        avg_rating=round(avg_rating, 2) if avg_rating else 0,
        labels=labels,
        values=values
    )


@app.route('/api/feedback')
def api_feedback():

    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row

    c = conn.cursor()
    c.execute("SELECT * FROM Feedback")

    rows = c.fetchall()
    conn.close()

    return jsonify([dict(row) for row in rows])


@app.route('/export-csv')
def export_csv():

    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute("SELECT * FROM Feedback")
    rows = c.fetchall()

    conn.close()

    output = StringIO()

    writer = csv.writer(output)

    writer.writerow([
        'ID',
        'Name',
        'Email',
        'Rating',
        'Comments',
        'Date'
    ])

    writer.writerows(rows)

    mem = BytesIO()
    mem.write(output.getvalue().encode('utf-8'))
    mem.seek(0)

    return send_file(
        mem,
        as_attachment=True,
        download_name="feedback.csv",
        mimetype='text/csv'
    )


if __name__ == '__main__':
    app.run(debug=True)