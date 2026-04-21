@app.route('/register', methods=['POST'])
def register():
    data = request.json

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO users (first_name, last_name, phone, email, gender, password)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        data['first_name'],
        data['last_name'],
        data['phone'],
        data['email'],
        data['gender'],
        data['password']
    ))

    conn.commit()
    conn.close()

    return jsonify({"message": "Registration successful"})