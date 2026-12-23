def books_with_authors(books, load_authors):
    result = []
    for book in books:
        names = load_authors([book["author_id"]])
        result.append({"title": book["title"], "author": names.get(book["author_id"])})
    return result
