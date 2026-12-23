def common_tags(posts: list) -> list:
    return sorted(set(posts[0]).intersection(*posts[1:]))
