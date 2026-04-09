from flask import Flask, render_template, request, jsonify, session, redirect
import mysql.connector
from chatbot import chatbot_response
import os

app = Flask(__name__)
app.secret_key = "rivox_secret"

# ✅ Database connection
db = None

# 🏠 Home page
@app.route("/")
def home():
    if "user" not in session:
        return redirect("/login")
    return render_template("index.html")

# 🔐 Login
@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        cursor = db.cursor()
        cursor.execute(
            "SELECT * FROM users WHERE email=%s AND password=%s",
            (email, password)
        )
        user = cursor.fetchone()

        if user:
            session["user"] = email
            return redirect("/")
        else:
            return "Wrong login"

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO users (email, password) VALUES (%s,%s)",
            (email, password)
        )
        db.commit()

        return redirect("/login")

    return render_template("register.html")

# 💬 Chat route
@app.route("/chat", methods=["POST"])
def chat():
    try:
        user_message = request.json.get("message", "")

        if user_message.strip() == "":
            return jsonify({"reply": "Please say something 😊"})

        bot_reply = chatbot_response(user_message)

        return jsonify({"reply": bot_reply})

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"reply": "Something went wrong 😢"}), 500


# 🚀 Run app (ONLY ONCE, LAST LINE)
if __name__ == "__main__":
    import os
app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
    