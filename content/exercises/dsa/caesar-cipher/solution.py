def caesar_cipher(s: str, shift: int) -> str:
    offset = shift % 26
    out = []
    for ch in s:
        if "a" <= ch <= "z":
            base = ord("a")
        elif "A" <= ch <= "Z":
            base = ord("A")
        else:
            out.append(ch)
            continue
        out.append(chr(base + (ord(ch) - base + offset) % 26))
    return "".join(out)
