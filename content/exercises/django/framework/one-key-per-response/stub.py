def cache_key(view_name, user_id, query):
    params = "&".join(f"{k}={v}" for k, v in query.items())
    return f"{view_name}:{user_id}:{params}"
