from flask import Blueprint, render_template, session, redirect, url_for, flash

admin_bp = Blueprint("admin", __name__, template_folder="../templates")


@admin_bp.route("/dashboard")
def dashboard():
    if session.get("user_role") != "admin":
        flash("Admin access required.", "warning")
        return redirect(url_for("auth.login"))
    return render_template("admin/dashboard.html")
