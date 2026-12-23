def books_with_authors(books, load_authors):
    ids = {book["author_id"] for book in books if book["author_id"] is not None}
    names = load_authors(sorted(ids)) if ids else {}
    return [{"title": book["title"], "author": names.get(book["author_id"])} for book in books]
