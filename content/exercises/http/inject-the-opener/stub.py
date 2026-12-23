import io
import urllib.request


def get_json(url: str, urlopen=urllib.request.urlopen):
    pass


def main():
    def canned(url):
        return io.BytesIO(b'{"id": 1, "name": "ada"}')

    print(get_json("https://api.test/users/1", urlopen=canned))
