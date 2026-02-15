from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import User

def register_routes(app):

    @app.route("/")
    def home():
        return redirect(url_for("login"))

    @app.route("/signup", methods=["GET", "POST"])
    def signup():
        if request.method == "POST":
            username = request.form.get("username", "").strip()
            email = request.form.get("email", "").strip()
            password = request.form.get("password", "").strip()

            if not username or not email or not password:
                flash("All fields are required.")
                return render_template("signup.html")

            existing_user = User.query.filter(
                (User.username == username) | (User.email == email)
            ).first()

            if existing_user:
                flash("User already exists (username/email already taken).")
                return render_template("signup.html")

            user = User(username=username, email=email)
            user.set_password(password)

            db.session.add(user)
            db.session.commit()

            flash("Signup successful. Please login.")
            return redirect(url_for("login"))

        return render_template("signup.html")

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            username = request.form.get("username", "").strip()
            password = request.form.get("password", "").strip()

            user = User.query.filter_by(username=username).first()

            if user and user.check_password(password):
                login_user(user)
                return redirect(url_for("welcome"))
            else:
                return redirect(url_for("error_page"))

        return render_template("login.html")

    @app.route("/welcome")
    @login_required
    def welcome():
        return render_template("welcome.html", user=current_user)

    @app.route("/logout")
    @login_required
    def logout():
        logout_user()
        flash("Logged out successfully.")
        return redirect(url_for("login"))

    @app.route("/error")
    def error_page():
        return render_template("error.html")
