
from flask import Flask, render_template, request, jsonify, redirect, session
import sqlite3
import random
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
from agent import help_hub_agent

app = Flask(__name__)
app.secret_key = "helphub-secret-key"


# DATABASE CONNECTION
def get_db():
    return sqlite3.connect("helphub.db")


# DATABASE CREATION
def init_db():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            service_type TEXT NOT NULL,
            applicant_name TEXT NOT NULL,
            mobile TEXT,
            email TEXT,
            address TEXT,
            description TEXT,
            submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


init_db()


# LOGIN REQUIRED DECORATOR
def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "user_email" not in session:
            return redirect("/")
        return function(*args, **kwargs)
    return wrapper


# LOGIN PAGE
@app.route("/")
def login():
    if "user_email" in session:
        return redirect("/home")

    return render_template("login.html")


# REGISTRATION
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not email or not password:
            return "Please enter email and password"

        if password != confirm_password:
            return "Passwords do not match"

        hashed_password = generate_password_hash(password)

        conn = get_db()
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users (email, password) VALUES (?, ?)",
                (email, hashed_password)
            )

            conn.commit()
            return redirect("/")

        except sqlite3.IntegrityError:
            return "Email already registered"

        finally:
            conn.close()

    return render_template("register.html")


# LOGIN FUNCTION
@app.route("/login", methods=["POST"])
def login_user():

    email = request.form.get("email", "").strip()
    password = request.form.get("password", "")

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password FROM users WHERE email = ?",
        (email,)
    )

    user = cursor.fetchone()
    conn.close()

    if user and check_password_hash(user[0], password):
        session.clear()
        session["user_email"] = email
        return redirect("/home")

    return "Invalid Email or Password"


# FORGOT PASSWORD
@app.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():

    if request.method == "POST":

        email = request.form.get("email", "").strip()

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id FROM users WHERE email = ?",
            (email,)
        )

        user = cursor.fetchone()
        conn.close()

        if not user:
            return "Email not registered"

        otp = str(random.randint(100000, 999999))

        session["reset_email"] = email
        session["reset_otp"] = otp

        print("HelpHub OTP:", otp)

        return render_template("verify_otp.html")

    return render_template("forgot_password.html")


# VERIFY OTP
@app.route("/verify-otp", methods=["POST"])
def verify_otp():

    otp = request.form.get("otp", "")

    if otp == session.get("reset_otp"):
        session["otp_verified"] = True
        return render_template("reset_password.html")

    return "Invalid OTP"


# RESET PASSWORD
@app.route("/reset-password", methods=["POST"])
def reset_password():

    if not session.get("otp_verified"):
        return "Please verify OTP first"

    new_password = request.form.get("new_password", "")
    confirm_password = request.form.get("confirm_password", "")

    if not new_password:
        return "Please enter a new password"

    if new_password != confirm_password:
        return "Passwords do not match"

    email = session.get("reset_email")

    if not email:
        return "Password reset session expired"

    hashed_password = generate_password_hash(new_password)

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE users SET password = ? WHERE email = ?",
        (hashed_password, email)
    )

    conn.commit()
    conn.close()

    session.pop("reset_email", None)
    session.pop("reset_otp", None)
    session.pop("otp_verified", None)

    return redirect("/")


# HOME PAGE
@app.route("/home")
@login_required
def home():
    return render_template("index.html")


# GOVERNMENT SERVICES
@app.route("/government")
@login_required
def government():
    return render_template("government.html")


@app.route("/online-government-applications")
@login_required
def online_government_applications():
    return render_template("online_government_applications.html")


@app.route("/public-services")
@login_required
def public_services():
    return render_template("public_services.html")


@app.route("/national-government-services")
@login_required
def national_government_services():
    return render_template("national_government_services.html")


@app.route("/government-schemes")
@login_required
def government_schemes():
    return render_template("government_schemes.html")


# CERTIFICATE SERVICES
@app.route("/certificate")
@login_required
def certificate():
    return render_template("certificate.html")


@app.route("/income-certificate")
@login_required
def income_certificate():
    return render_template("income_certificate.html")


@app.route("/community-certificate")
@login_required
def community_certificate():
    return render_template("community_certificate.html")


@app.route("/death-certificate")
@login_required
def death_certificate():
    return render_template("death_certificate.html")


@app.route("/birth-certificate")
@login_required
def birth_certificate():
    return render_template("birth_certificate.html")


# EDUCATION SERVICES
@app.route("/education")
@login_required
def education():
    return render_template("education.html")


@app.route("/online-courses")
@login_required
def online_courses():
    return render_template("online_courses.html")


@app.route("/scholarships")
@login_required
def scholarships():
    return render_template("scholarships.html")


@app.route("/college-education")
@login_required
def college_education():
    return render_template("college_education.html")


@app.route("/school-education")
@login_required
def school_education():
    return render_template("school_education.html")


# UTILITY SERVICES
@app.route("/utility")
@login_required
def utility():
    return render_template("utility.html")


@app.route("/electricity-services")
@login_required
def electricity_services():
    return render_template("electricity_services.html")


@app.route("/water-services")
@login_required
def water_services():
    return render_template("water_services.html")


@app.route("/gas-services")
@login_required
def gas_services():
    return render_template("gas_services.html")


@app.route("/internet-services")
@login_required
def internet_services():
    return render_template("internet_services.html")


# AI ASSISTANT
@app.route("/ask-ai", methods=["POST"])
@login_required
def ask_ai():

    data = request.get_json(silent=True) or {}

    question = data.get("question", "")

    if not question:
        question = request.form.get("question", "")

    if not question.strip():
        return jsonify({
            "answer": "Please enter your question."
        })

    answer = help_hub_agent(question)

    return jsonify({
        "answer": answer
    })


# SUBMIT APPLICATION
@app.route("/submit-application", methods=["POST"])
@login_required
def submit_application():

    service_type = request.form.get("service_type", "")
    applicant_name = request.form.get("applicant_name", "")
    mobile = request.form.get("mobile", "")
    email = request.form.get("email", "")
    address = request.form.get("address", "")
    description = request.form.get("description", "")

    if not service_type or not applicant_name:
        return "Service Type and Applicant Name are required"

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO applications
        (service_type, applicant_name, mobile, email, address, description)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        service_type,
        applicant_name,
        mobile,
        email,
        address,
        description
    ))

    conn.commit()
    conn.close()

    return "Application submitted successfully!"


# ADMIN DASHBOARD
@app.route("/admin-applications")
@login_required
def admin_applications():

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, service_type, applicant_name, mobile,
               email, address, description, submitted_at
        FROM applications
        ORDER BY id DESC
    """)

    applications = cursor.fetchall()
    conn.close()

    return render_template(
        "admin_applications.html",
        applications=applications
    )


# LOGOUT
@app.route("/logout")
def logout():

    session.clear()

    response = redirect("/")
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"

    return response


# RUN APPLICATION
if __name__ == "__main__":
    app.run(debug=True)
