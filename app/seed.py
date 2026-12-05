from werkzeug.security import generate_password_hash

from .extensions import db
from .models import Department, User


def seed_initial_data():
    """Create required initial records on a fresh DB. Safe to run repeatedly."""
    admin_email = "admin@hms.local"
    admin = User.query.filter_by(email=admin_email).first()
    if not admin:
        admin = User(
            name="Administrator",
            email=admin_email,
            password_hash=generate_password_hash("admin123"),
            role="admin",
            is_active=True,
        )
        db.session.add(admin)

    default_departments = [
        ("General Medicine", "Primary care and general consultation"),
        ("Cardiology", "Heart and cardiovascular care"),
        ("Orthopedics", "Bones, joints, and musculoskeletal care"),
    ]
    for name, desc in default_departments:
        if not Department.query.filter_by(name=name).first():
            db.session.add(Department(name=name, description=desc))

    db.session.commit()
