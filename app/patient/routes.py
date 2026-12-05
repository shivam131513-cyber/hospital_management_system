from flask import Blueprint, render_template, session, redirect, url_for, flash

patient_bp = Blueprint("patient", __name__, template_folder="../templates")


@patient_bp.route("/dashboard")
def dashboard():
    if session.get("user_role") != "patient":
        flash("Patient access required.", "warning")
        return redirect(url_for("auth.login"))
    return render_template("patient/dashboard.html")
