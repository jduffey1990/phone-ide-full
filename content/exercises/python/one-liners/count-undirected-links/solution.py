def distinct_links(links: list) -> int:
    return len({frozenset(link) for link in links})
