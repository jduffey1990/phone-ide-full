def test_python_files():
    """Keep the filenames that finish with '.py'."""
    assert python_files(["a.py", "b.pyc", "py", "c.txt", "d.py"]) == ["a.py", "d.py"]


def test_images():
    """Keep the filenames that finish with '.png', '.jpg' or '.gif'. One call per name, no `or`."""
    assert images(["a.png", "b.txt", "c.jpg", "d.gif", "png.doc"]) == ["a.png", "c.jpg", "d.gif"]
