from flask import Flask, render_template, request, jsonify , redirect , url_for
import mysql.connector
import google.generativeai as genai
import re

app = Flask(__name__)


genai.configure(api_key='AIzaSyAMYBfhw23Pm9P7mQIH0-UHwQpJIAh4Aa0')
model = genai.GenerativeModel('gemini-2.0-flash')
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="sandeep123",
        database="chatbot_db"
    )
@app.route('/', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form['email']
        password = request.form['password']
        phone_number = request.form['phone_number']

        conn = get_db_connection()
        cur = conn.cursor()

        insert_query = """
        INSERT INTO login_form(name, email, phone_number, password)
        VALUES (%s, %s, %s, %s)
        """

        cur.execute(insert_query, (name, email, phone_number, password))
        conn.commit()
        cur.close()
        conn.close()
        return render_template('login_register.html')
    return render_template('login_register.html')    
@app.route('/login', methods=['GET', 'POST'])
def login():
    
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("SELECT * FROM login_form WHERE email=%s AND password=%s", (email, password))
        user = cur.fetchone()

        cur.close()
        conn.close()

        if user:
            return render_template('index.html')  
        else:
            return "Invalid login"

    return render_template("login_register.html",show_login=True)

@app.route('/cart')
def cart():
    return render_template('cart.html')
@app.route('/index')
def index():
    return render_template('index.html')
@app.route('/vegetables')
def vegetables():
    return render_template('vegetables.html')

@app.route('/dairy')
def dairy():
    return render_template('dairy.html')

@app.route('/snacks')
def snacks():
    return render_template('snacks.html')

@app.route('/groceries')
def groceries():
    return render_template('groceries.html')

@app.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        email = request.form['email']
        new_password = request.form['new_password']

        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM login_form WHERE email = %s", (email,))
        user = cur.fetchone()

        if user:
            # Update password
            cur.execute("UPDATE login_form SET password = %s WHERE email = %s", (new_password, email))
            conn.commit()
            cur.close()
            conn.close()
            return redirect(url_for('login'))  
        else:
            cur.close()
            conn.close()
            return "Email not found. Please try again."

    return render_template('forgot_password.html')


@app.route('/fruits')
def fruits():
    return render_template('fruits.html')
@app.route('/chatbot')
def chatbot():
    return render_template('chatbot.html')
@app.route('/get-data')
def get_data():
    user_input = request.args.get('user-input', '').strip()

    if not user_input:
        return jsonify({"error": "No input provided"}), 400

    try:
        prompt = f"""
{user_input}
List only the ingredients required.
Each ingredient on a new line.
Use format: 
number. emoji ingredient_name

Example:
1. 🧅 Onion
2. 🧄 Garlic
3. 🍅 Tomato
4. 🧂 Salt
"""

        response = model.generate_content(prompt)

        if not response or not response.text:
            return jsonify({"error": "Gemini API didn't return ingredients."})

        lines = response.text.strip().split("\n")
        ingredients = []

        for line in lines:
            line = line.strip()
            if line and '.' in line:
                try:
                    parts = line.split('.', 1)[1].strip().split(' ', 1)
                    if len(parts) == 2:
                        _, ing = parts
                        # Clean ingredient name — remove anything in brackets and convert to lower
                        clean_ing = re.sub(r'\(.*?\)', '', ing).strip().lower()
                        ingredients.append(clean_ing)
                except:
                    continue

        if not ingredients:
            return jsonify({"error": "No ingredients extracted from Gemini response."})

        # DB Check
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="sandeep123",
            database="chatbot_db"
        )
        cur = conn.cursor()

      
    
    

        found = []
        not_found = []

        for ing in ingredients:
            cur.execute("""
                SELECT 1 FROM ingredients 
                WHERE LOWER(name) = %s
                LIMIT 1
            """, (ing,))

            if cur.fetchone():
                found.append(ing)
            else:
                not_found.append(ing)

        cur.close()
        conn.close()

        return jsonify({
            "found": found,
            "not_found": not_found
        })
    

    except Exception as e:
        print("Error:", str(e))
        return jsonify({"error": f"Internal error: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True)


