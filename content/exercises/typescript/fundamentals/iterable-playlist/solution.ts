export class Playlist {
  private readonly songs: string[]

  constructor(songs: string[]) {
    this.songs = [...songs]
  }

  *[Symbol.iterator](): Iterator<string> {
    yield* this.songs
  }
}
