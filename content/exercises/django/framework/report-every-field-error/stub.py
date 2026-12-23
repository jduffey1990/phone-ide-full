def validate_signup(data):
    cleaned = {}

    email = (data.get("email") or "").strip().lower()
    if "@" not in email:
        return {}, {"email": ["Enter a valid email."]}
    cleaned["email"] = email

    username = (data.get("username") or "").strip()
    if not 3 <= len(username) <= 20:
        return {}, {"username": ["Use 3 to 20 characters."]}
    cleaned["username"] = username

    return cleaned, {}
