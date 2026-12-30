
import json
import hashlib
import secrets
import hmac
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "accounts.json"

PASSWORD_ITERATIONS = 200000


def load_accounts():
    """Load registered accounts from the JSON file."""

    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_accounts(accounts):
    """Save accounts to the JSON file."""

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(DATA_FILE, "w") as file:
        json.dump(accounts, file, indent=4)


def hash_password(password, salt):
    """Create a secure hash of a password."""

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        PASSWORD_ITERATIONS
    )

    return password_hash.hex()


def register_account(username, password):
    """Create a new account."""

    accounts = load_accounts()

    username = username.strip().lower()

    if len(username) < 3:
        raise ValueError("Username must have at least 3 characters.")

    if not username.isalnum():
        raise ValueError(
            "Username can only contain letters and numbers."
        )

    if len(password) < 8:
        raise ValueError("Password must have at least 8 characters.")

    for account in accounts:
        if account["username"] == username:
            raise ValueError("That username is already taken.")

    if accounts:
        account_id = max(
            account["account_id"] for account in accounts
        ) + 1
    else:
        account_id = 1

    salt = secrets.token_hex(16)

    new_account = {
        "account_id": account_id,
        "username": username,
        "password_salt": salt,
        "password_hash": hash_password(password, salt),
        "student_id": None
    }

    accounts.append(new_account)
    save_accounts(accounts)

    return new_account


def login_account(username, password):
    """Check login credentials."""

    accounts = load_accounts()
    username = username.strip().lower()

    for account in accounts:
        if account["username"] == username:

            entered_hash = hash_password(
                password,
                account["password_salt"]
            )

            if hmac.compare_digest(
                entered_hash,
                account["password_hash"]
            ):
                return account

            break

    raise ValueError("Incorrect username or password.")


def link_student_profile(account_id, student_id):
    """Connect an account to its student profile."""

    accounts = load_accounts()

    for account in accounts:
        if account["account_id"] == account_id:

            if account["student_id"] is not None:
                raise ValueError(
                    "This account already has a student profile."
                )

            account["student_id"] = student_id
            save_accounts(accounts)

            return account

    raise ValueError("Account not found.")


def get_account_by_id(account_id):
    """Find an account using its account ID."""

    accounts = load_accounts()

    for account in accounts:
        if account["account_id"] == account_id:
            return account

    return None
