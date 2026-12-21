import hashlib
import re
import secrets
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().with_name("accounts.sqlite3")
PASSWORD_ITERATIONS = 600_000
PASSWORD_MIN_LENGTH = 8
PASSWORD_MAX_LENGTH = 128
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


# Create the local account table when authentication is first used.
def initialize_accounts():
    connection = sqlite3.connect(DATABASE_PATH, timeout=10)
    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS accounts (
                email TEXT PRIMARY KEY,
                salt BLOB NOT NULL,
                password_hash BLOB NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        connection.commit()
    finally:
        connection.close()


# Validate and standardize an email address before using it as an account ID.
def normalize_email(email):
    normalized = str(email).strip().casefold()
    if len(normalized) > 254 or not EMAIL_PATTERN.fullmatch(normalized):
        raise ValueError("Enter a valid email address.")
    return normalized


# Derive a one-way password hash using a per-account random salt.
def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        PASSWORD_ITERATIONS,
    )


# Store a new account without ever saving its plain-text password.
def create_account(email, password):
    normalized_email = normalize_email(email)
    if not isinstance(password, str) or not (
        PASSWORD_MIN_LENGTH <= len(password) <= PASSWORD_MAX_LENGTH
    ):
        raise ValueError("Password must be between 8 and 128 characters.")
    initialize_accounts()
    salt = secrets.token_bytes(16)
    password_hash = hash_password(password, salt)
    connection = sqlite3.connect(DATABASE_PATH, timeout=10)
    try:
        connection.execute(
            "INSERT INTO accounts (email, salt, password_hash) VALUES (?, ?, ?)",
            (normalized_email, salt, password_hash),
        )
        connection.commit()
    except sqlite3.IntegrityError as error:
        raise ValueError(
            "An account with that email already exists. Please log in."
        ) from error
    finally:
        connection.close()
    return normalized_email


# Verify the supplied credentials and return an email only on a match.
def authenticate(email, password):
    try:
        normalized_email = normalize_email(email)
    except ValueError:
        normalized_email = ""
    if not isinstance(password, str) or len(password) > PASSWORD_MAX_LENGTH:
        password = ""
    initialize_accounts()
    connection = sqlite3.connect(DATABASE_PATH, timeout=10)
    try:
        row = connection.execute(
            "SELECT salt, password_hash FROM accounts WHERE email = ?",
            (normalized_email,),
        ).fetchone()
    finally:
        connection.close()
    salt = row[0] if row else b"ai-interviewer-dummy-salt"
    expected_hash = row[1] if row else b"\x00" * 32
    supplied_hash = hash_password(password, salt)
    if row and secrets.compare_digest(supplied_hash, expected_hash):
        return normalized_email
    return None
