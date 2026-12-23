END = "$"


class Trie:
    def __init__(self) -> None:
        self.root = {}

    def add(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node[END] = True

    def starting_with(self, prefix: str) -> list[str]:
        node = self.root
        for ch in prefix:
            if ch not in node:
                return []
            node = node[ch]
        words = []
        stack = [(node, prefix)]
        while stack:
            node, text = stack.pop()
            for key, child in node.items():
                if key == END:
                    words.append(text)
                else:
                    stack.append((child, text + key))
        return sorted(words)
