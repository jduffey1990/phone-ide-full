import io
import json
import urllib.request


def get_json(url: str, urlopen=urllib.request.urlopen):
    with urlopen(url) as resp:
        body = resp.read()
    return json.loads(body.decode("utf-8"))


def main():
    def canned(url):
        return io.BytesIO(b'{"id": 1, "name": "ada"}')

    print(get_json("https://api.test/users/1", urlopen=canned))
