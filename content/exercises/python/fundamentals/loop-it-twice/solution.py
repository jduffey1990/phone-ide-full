class Playlist:

    def __init__(self, songs):
        self.songs = list(songs)

    def __iter__(self):
        yield from self.songs
