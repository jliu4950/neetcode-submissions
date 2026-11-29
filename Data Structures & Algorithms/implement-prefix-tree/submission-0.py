class TrieNode:
    def __init__(self):
        self.children = {}
        self.if_end = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        cur.if_end = True

    def _find(self, prefix: str) -> TrieNode:
        cur = self.root
        for ch in prefix:
            if ch not in cur.children:
                return None
            cur = cur.children[ch]
        return cur

    def search(self, word: str) -> bool:
        node = self._find(word)
        if node is not None and node.if_end == True:
            return True
        return False

    def startsWith(self, prefix: str) -> bool:
        node = self._find(prefix)
        return node != None
        
        