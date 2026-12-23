class Playlist:

    def __init__(self, songs):
        self.songs = list(songs)
        self.position = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.position >= len(self.songs):
            raise StopIteration
        song = self.songs[self.position]
        self.position += 1
        return song
