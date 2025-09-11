from flask import Flask, request, render_template, redirect, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.secret_key = "weorjeotjiyhtuy9j0hmgh9gf8dfgdsf6dvvnbmn"

DATABASE_URL = "postgresql+psycopg2://postgres:%40Darshik123@localhost:5432/auth"

app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URL

db = SQLAlchemy(app)


# ------------------------------------------------User Table------------------------------------------------
class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(50), nullable=False, unique=True)
    password = db.Column(db.String(255))


# ------------------------------------------------Register------------------------------------------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":

        # Validate Form Data (support both form and JSON)
        if request.is_json:
            data = request.get_json()
            username = data.get("username")
            password = data.get("password")
            email = data.get("email")
        else:
            username = request.form.get("username")
            password = request.form.get("password")
            email = request.form.get("email")

        if not (username and password and email):
            return jsonify({"error": "All fields are required!"}), 400

        existing_user = User.query.filter(
            (User.username == username) | (User.email == email)
        ).first()
        if existing_user:
            return jsonify({"error": "User already exists!"}), 409

        # Hash Password
        hashed_password = generate_password_hash(password)

        new_user = User(username=username, email=email, password=hashed_password)

        # Save user in the Database
        db.session.add(new_user)
        db.session.commit()

        return jsonify({"message": "User registered successfully!"}), 201

    return jsonify({"error": "Method not allowed"}), 405


# ------------------------------------------------Login------------------------------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # Support both form and JSON data
        if request.is_json:
            data = request.get_json()
            email = data.get("email")
            password = data.get("password")
        else:
            email = request.form.get("email")
            password = request.form.get("password")

        if not (email and password):
            return jsonify({"error": "All fields are required!"}), 400

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):
            session["user_id"] = user.id
            session["username"] = user.username
            return (
                jsonify(
                    {
                        "message": "Login successful!",
                        "user": {"id": user.id, "username": user.username},
                    }
                ),
                200,
            )
        else:
            return jsonify({"error": "Invalid email or password!"}), 401

    return jsonify({"error": "Method not allowed"}), 405


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
