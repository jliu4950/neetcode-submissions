class TrieNode:
    def __init__(self):
        self.children = {}
        self.if_end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        
    def addWord(self, word: str) -> None:
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        cur.if_end = True

    def search(self, word: str) -> bool:
        n = len(word)
        #print("~~~")
        def dfs(node,i):
            if i == n:
                return node.if_end
            
            ch = word[i]
            if ch == ".":
                for nxt_ch in node.children:
                    nxt_node = node.children[nxt_ch]
                    if dfs(nxt_node,i + 1):
                        return True
            elif ch in node.children:
                nxt_node = node.children[ch]
                if dfs(nxt_node, i + 1):
                    return True
            return False
        
        return dfs(self.root,0)
            