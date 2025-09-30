"""
Name: Dshawan Dunwell
ID: 0040002060
"""

class Boggle:
    def __init__(self, grid=None, dictionary=None):
        self.grid = []
        self.dictionary = []
        self.solutions = set()
        self._trie = {}

        if grid is not None:
            self.setGrid(grid)
        if dictionary is not None:
            self.setDictionary(dictionary)

    def setGrid(self, grid):
        self.grid = grid
        self.solutions = set()

    def setDictionary(self, dictionary):
        self.dictionary = dictionary
        self._trie = self._build_trie()
        self.solutions = set()

    def _build_trie(self):
        root = {}
        for word in self.dictionary:
            node = root
            for char in word.lower():
                node = node.setdefault(char, {})
            node['$'] = True 
        return root

    def getSolution(self):
        self.solutions = set()
        
        if not self.grid or not self.dictionary:
            return []
        
        rows = len(self.grid)
        for r in range(rows):
            if r < len(self.grid):
                for c in range(len(self.grid[r])):
                    self._dfs(r, c, self._trie, "", set())
        
        return sorted(list(self.solutions))

    def _dfs(self, r, c, node, current_word, visited):
        rows = len(self.grid)
        if not (0 <= r < rows and 0 <= c < len(self.grid[r])) or (r, c) in visited:
            return
        
        letters = self.grid[r][c].lower()

        temp_node = node
        for char in letters:
            if char in temp_node:
                temp_node = temp_node[char]
            else:
                return
        
        new_word = current_word + letters
        
        if '$' in temp_node and len(new_word) >= 3:
            self.solutions.add(new_word.upper())
        
        visited.add((r, c))

        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                self._dfs(r + dr, c + dc, temp_node, new_word, visited)

        visited.remove((r, c))


def main():
    grid = [["T", "W", "Y", "R"], ["E", "N", "P", "H"],["G", "Z", "Qu", "R"],["O", "N", "T", "A"]]
    dictionary = ["art", "ego", "gent", "get", "net", "new", "newt", "prat", "pry", "qua", "quart", "quartz", "rat", "tar", "tarp", "ten", "went", "wet", "arty", "rhr", "not", "quar"]
    
    print("\nGrid:")
    for row in grid:
        print(row)
    
    print("\nDictonary:", dictionary)

    mygame = Boggle(grid, dictionary)
    found_words= mygame.getSolution()

    print("\nFound Words (3+ letters):")
    print(found_words)

    grid2= [
        ["A","B","C","D"],
        ["E","F","G","H"],
        ["I","J","K","L"],
        ["A","B","C","D"]
    ]
    dictionary2=["ABEF","AFJIEB","DGKD","DGKA"]

    game2= Boggle(grid2, dictionary2)
    print("Grid:", grid2)
    print("Dictonary:", dictionary)
    print("Found Words:",game2.getSolution())

if __name__ == "__main__":
    main()
