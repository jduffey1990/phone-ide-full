from urllib.parse import urlparse


def normalize_url(url):
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url

    parsed = urlparse(url)
    path = parsed.path.rstrip('/')

    return f"{parsed.scheme}://{parsed.netloc}{path}"
