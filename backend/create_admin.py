from getpass import getpass

from app import create_app
from app.extensions import db
from app.models import Role, User
from app.utils.auth import hash_password

ROLE_NAMES = [
    "SUPER_ADMIN",
    "FACTORY_ADMIN",
    "ENGINEER",
    "OPERATOR",
    "USER",
]

app = create_app()

with app.app_context():
    name = input("Admin name: ").strip()
    email = input("Admin email: ").strip().lower()

    if not name or not email:
        raise SystemExit("Name and email are required.")

    if User.query.filter_by(email=email).first():
        raise SystemExit("This email already exists. No changes made.")

    password = getpass("Create admin password: ")
    confirm_password = getpass("Confirm admin password: ")

    if len(password) < 12:
        raise SystemExit("Use a password with at least 12 characters.")

    if password != confirm_password:
        raise SystemExit("Passwords do not match.")

    try:
        roles = {}

        for role_name in ROLE_NAMES:
            role = Role.query.filter_by(name=role_name).first()

            if role is None:
                role = Role(name=role_name)
                db.session.add(role)

            roles[role_name] = role

        db.session.flush()

        admin = User(
            name=name,
            email=email,
            password_hash=hash_password(password),
            role_id=roles["SUPER_ADMIN"].id,
            is_active=True,
        )

        db.session.add(admin)
        db.session.commit()

        print("\nSUCCESS: Admin account created.")
        print("Name:", admin.name)
        print("Email:", admin.email)
        print("Role:", admin.role.name)
        print("Total roles:", Role.query.count())
        print("Total users:", User.query.count())

    except Exception:
        db.session.rollback()
        raise
##