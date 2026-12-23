def flood_fill(
    image: list[list[int]], sr: int, sc: int, new_color: int
) -> list[list[int]]:
    nexty = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    color = image[sr][sc]
    if color == new_color:
        return image

    def fill(sr, sc):
        if not (0 <= sr < len(image) and 0 <= sc < len(image[0])):
            return

        this_color = image[sr][sc]
        if this_color != color:
            return
        else:
            image[sr][sc] = new_color
            for locus in nexty:
                row = sr + locus[0]
                column = sc + locus[1]
                fill(row, column)

    fill(sr, sc)
    return image
