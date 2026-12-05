from flask import Blueprint, render_template, session, redirect, url_for, flash

doctor_bp = Blueprint("doctor", __name__, template_folder="../templates")


@doctor_bp.route("/dashboard")
def dashboard():
    if session.get("user_role") != "doctor":
        flash("Doctor access required.", "warning")
        return redirect(url_for("auth.login"))
    return render_template("doctor/dashboard.html")
