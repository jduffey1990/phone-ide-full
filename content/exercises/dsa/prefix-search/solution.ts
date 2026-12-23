type TrieNode = { children: Map<string, TrieNode>; word: boolean };

export class Trie {
  private root: TrieNode = { children: new Map(), word: false };

  add(word: string): void {
    let node = this.root;
    for (const ch of word) {
      let next = node.children.get(ch);
      if (!next) {
        next = { children: new Map(), word: false };
        node.children.set(ch, next);
      }
      node = next;
    }
    node.word = true;
  }

  startingWith(prefix: string): string[] {
    let node: TrieNode | undefined = this.root;
    for (const ch of prefix) {
      node = node.children.get(ch);
      if (!node) return [];
    }
    const out: string[] = [];
    const walk = (n: TrieNode, path: string) => {
      if (n.word) out.push(path);
      const sorted = [...n.children].sort(([a], [b]) => (a < b ? -1 : 1));
      for (const [ch, child] of sorted) walk(child, path + ch);
    };
    walk(node, prefix);
    return out;
  }
}
