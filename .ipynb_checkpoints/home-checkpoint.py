from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# Initialize database
def init_db():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT,
            password TEXT
        )
    ''')
    
    conn.commit()
    conn.close()

init_db()

# HOME PAGE
@app.route('/')
def home():
    return render_template('index.html')


# REGISTER USER
@app.route('/register', methods=['POST'])
def register():
    data = request.json
    
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    cursor.execute("INSERT INTO users (email, password) VALUES (?, ?)",
                   (data['email'], data['password']))
    
    conn.commit()
    conn.close()
    
    return jsonify({"message": "User registered successfully"})


# LOGIN USER
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM users WHERE email=? AND password=?",
                   (data['email'], data['password']))
    
    user = cursor.fetchone()
    conn.close()
    
    if user:
        return jsonify({"status": "success"})
    else:
        return jsonify({"status": "fail"})


if __name__ == '__main__':
    app.run(debug=True)