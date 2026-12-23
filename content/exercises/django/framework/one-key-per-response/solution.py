import hashlib
from urllib.parse import urlencode


def cache_key(view_name, user_id, query):
    canonical = urlencode(sorted(query.items()))
    raw = f"{view_name}:{user_id}:{canonical}"
    return f"{view_name}:" + hashlib.sha256(raw.encode()).hexdigest()
