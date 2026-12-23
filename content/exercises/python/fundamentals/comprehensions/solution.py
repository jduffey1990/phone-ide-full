def index_emails(users):
    return {u["name"]: u["email"].lower() for u in users if u["active"]}
