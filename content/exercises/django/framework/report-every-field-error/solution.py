def validate_signup(data):
    cleaned = {}
    errors = {}

    email = (data.get("email") or "").strip().lower()
    if "@" not in email:
        errors.setdefault("email", []).append("Enter a valid email.")
    cleaned["email"] = email

    username = (data.get("username") or "").strip()
    if not 3 <= len(username) <= 20:
        errors.setdefault("username", []).append("Use 3 to 20 characters.")
    cleaned["username"] = username

    if errors:
        return {}, errors
    return cleaned, {}
