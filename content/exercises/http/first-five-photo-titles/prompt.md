Given an album id, fetch `https://jsonplaceholder.typicode.com/photos?albumId=ID` and return a pair: how many photos the album has, then the titles of the first five only.
An album with fewer than five photos returns the titles it has.

```text
Input: 3
Response: 50 photos titled "photo 1" to "photo 50"
Output: [50, ["photo 1", "photo 2", "photo 3", "photo 4", "photo 5"]]
```
