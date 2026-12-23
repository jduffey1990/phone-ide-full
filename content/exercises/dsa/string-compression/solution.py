def compress(s: str) -> str:
    parts = []
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        parts.append(s[i] + str(j - i))
        i = j

    compressed = "".join(parts)
    return compressed if len(compressed) < len(s) else s
