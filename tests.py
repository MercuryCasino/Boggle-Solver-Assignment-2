"""
Name: Dshawan Dunwell
SID: 004002060
"""

import unittest
import sys

# have to tell the unittest the PATH to find boggle_solver.py and the Boggle Class
sys.path.append("/home/codio/workspace/") 

from boggle_solver import Boggle

class TestSuite_Alg_Scalability_Cases(unittest.TestCase):
    """Tests the solver's performance with various grid and dictionary sizes."""

    def test_Normal_case_3x3(self):
        """Test a basic 3x3 grid."""
        grid = [["A", "B", "C"],["D", "E", "F"],["G", "H", "I"]]
        dictionary = ["abc", "abdhi", "abi", "ef", "cfi", "dea"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        
        # Normalize output for comparison (uppercase, sorted)
        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["abc", "abdhi", "cfi", "dea"]])
        self.assertEqual(expected, solution)

    
    def test_Normal_case_4x4(self):
        """Test a standard 4x4 grid."""
        grid = [
            ["T", "W", "Y", "R"],
            ["E", "N", "P", "H"],
            ["G", "Z", "Qu", "R"],
            ["O", "N", "T", "A"]
        ]
        dictionary = ["art", "ego", "gent", "get", "net", "new", "newt", "prat",
                      "pry", "qua", "quart", "quartz", "rat", "tar", "tarp",
                      "ten", "went", "wet", "not", "quar"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()

        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ['art', 'ego', 'gent', 'get', 'net', 
                                              'new', 'newt', 'prat', 'pry', 'qua', 
                                              'quar', 'quart', 'quartz', 'rat', 
                                              'tar', 'tarp', 'ten', 'went', 'wet']])
        self.assertEqual(expected, solution)

    def test_Normal_case_5x5(self):
        """Test a larger 5x5 grid to check scalability."""
        grid = [
            ["A", "B", "C", "D", "E"],
            ["F", "G", "H", "I", "J"],
            ["K", "L", "M", "N", "O"],
            ["P", "Qu", "R", "S", "T"],
            ["U", "V", "W", "X", "Y"]
        ]
        dictionary = ["jostle", "quirk", "minstrels", "fghin", "nope"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()

        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["fghin"]])
        self.assertEqual(expected, solution)

    def test_Normal_case_6x6(self):
        """Test a 6x6 grid."""
        grid = [
            ["H", "E", "L", "L", "O", "W"],
            ["O", "R", "L", "D", "A", "B"],
            ["C", "D", "E", "F", "G", "H"],
            ["I", "J", "K", "L", "M", "N"],
            ["O", "P", "Qu", "R", "S", "T"],
            ["U", "V", "W", "X", "Y", "Z"]
        ]
        dictionary = ["hello", "world", "quest", "jklm", "python"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        
        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["hello","jklm"]])
        self.assertEqual(expected, solution)
        
    def test_Normal_case_7x7(self):
        """Test a large 7x7 grid."""
        grid = [
            ["E", "R", "T", "Y", "U", "I", "O"],
            ["A", "S", "D", "F", "G", "H", "J"],
            ["K", "L", "Z", "X", "C", "V", "B"],
            ["N", "M", "Qu", "W", "E", "R", "T"],
            ["Y", "U", "I", "O", "P", "A", "S"],
            ["D", "F", "G", "H", "J", "K", "L"],
            ["Z", "X", "C", "V", "B", "N", "M"]
        ]
        dictionary = ["qwerty", "sad", "ask", "quest", "queen", "puzzle", "zoom"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()

        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["ask"]])
        self.assertEqual(expected, solution)

    def test_Normal_case_8x8(self):
        """Test an 8x8 grid."""
        grid = [
            ["A", "B", "C", "D", "E", "F", "G", "H"],
            ["I", "J", "K", "L", "M", "N", "O", "P"],
            ["Qu", "R", "S", "T", "U", "V", "W", "X"],
            ["Y", "Z", "A", "B", "C", "D", "E", "F"],
            ["G", "H", "I", "J", "K", "L", "M", "N"],
            ["O", "P", "R", "S", "T", "U", "V", "W"],
            ["X", "Y", "Z", "A", "B", "C", "D", "E"],
            ["F", "G", "H", "I", "J", "K", "L", "M"]
        ]
        dictionary = ["quit", "quest", "stuv", "abci", "ghijkl"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        
        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["stuv","ghijkl"]])
        self.assertEqual(expected, solution)

    def test_Normal_case_9x9(self):
        """Test a 9x9 grid."""
        letters = "ABCDEFGHI"
        grid = []
        for i in range(9):
            row = []
            for j in range(9):
                row.append(letters[(i + j) % len(letters)])
            grid.append(row)
        grid[4][4] = "Qu"
        dictionary = ["ace", "fig", "hid", "bead", "quest"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()

        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["ace"]])
        self.assertEqual(expected, solution)
        
    def test_Normal_case_10x10(self):
        """Test a 10x10 grid to represent larger sizes."""
        grid = [
            ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"],
            ["K", "L", "M", "N", "O", "P", "Qu", "R", "S", "T"],
            ["U", "V", "W", "X", "Y", "Z", "A", "B", "C", "D"],
            ["E", "F", "G", "H", "I", "J", "K", "L", "M", "N"],
            ["O", "P", "R", "S", "T", "U", "V", "W", "X", "Y"],
            ["Z", "A", "B", "C", "D", "E", "F", "G", "H", "I"],
            ["J", "K", "L", "M", "N", "O", "P", "R", "S", "T"],
            ["U", "V", "W", "X", "Y", "Z", "A", "B", "C", "D"],
            ["E", "F", "G", "H", "I", "J", "K", "L", "M", "N"],
            ["O", "P", "R", "S", "T", "U", "V", "W", "X", "Y"]
        ]
        dictionary = ["ace", "klm", "quart", "south", "north", "west"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        
        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["klm"]])
        self.assertEqual(expected, solution)

    def test_Normal_case_11x11(self):
        """Test an 11x11 grid."""
        letters = "ABCDEFGHIJK"
        grid = [list(letters) for _ in range(11)]
        dictionary = ["ace", "bad", "fab", "jig", "keg"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        
        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in []])
        self.assertEqual(expected, solution)

    def test_Normal_case_12x12(self):
        """Test a 12x12 grid to represent the upper range of sizes."""
        letters = "ABCDEFGHIJKLMNOPQuRSTUVWXYZ"
        grid = []
        for i in range(12):
            row = []
            for j in range(12):
                row.append(letters[(i * 12 + j) % len(letters)])
            grid.append(row)
        
        dictionary = ["abc", "def", "ghijkl", "boggle"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        
        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["abc", "def", "ghijkl"]])
        self.assertEqual(expected, solution)

    def test_Normal_case_13x13(self):
        """Test a 13x13 grid."""
        letters = "ABCDEFGHIJKLM"
        grid = []
        for i in range(13):
            row = list(letters)
            letters = letters[1:] + letters[0] # Rotate letters
            grid.append(row)
        dictionary = ["ace", "big", "gem", "clam", "flag"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()

        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["ace"]])
        self.assertEqual(expected, solution)


    def test_Extremely_Large_Dictionary(self):
        """Test a simple grid with a very large dictionary."""
        grid = [["A", "B", "C"], ["D", "E", "F"]]

        dictionary = [
            "fed", "cab", "bad", "fad", "ace", "bed", "cad", "fade", "face", 
            "apple", "banana", "cherry", "date", "elderberry", "fig", "grape", 
            "bandana", "boggle", "cabbage", "deface", "fable", "fabric", 
            "badger", "cable", "facet"
        ]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        

        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in [
            "bad","bed","fed"
        ]])
        self.assertEqual(expected, solution)


class TestSuite_Simple_Edge_Cases(unittest.TestCase):
    """Tests simple edge cases and basic rule enforcement."""
    
    def test_SquareGrid_case_1x1(self):
        """Test a 1x1 grid; no words >= 3 letters are possible."""
        grid = [["A"]];
        dictionary = ["a", "b", "c"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        
        solution = sorted([x.upper() for x in solution])
        expected = sorted([])
        self.assertEqual(expected, solution)

    def test_EmptyGrid_case_0x0(self):
        """Test that an empty grid yields no results."""
        grid = [[]];
        dictionary = ["hello", "there", "general", "kenobi"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        
        solution = sorted([x.upper() for x in solution])
        expected = sorted([])
        self.assertEqual(expected, solution)
        
    def test_Words_Must_Be_3_Chars(self):
        """Test that words shorter than 3 letters are ignored."""
        grid = [["A", "B", "C"], ["D", "E", "F"]]
        dictionary = ["a", "be", "fed", "cab"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        
        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["fed"]])
        self.assertEqual(expected, solution)
        
    def test_No_Words_In_Grid(self):
        """Test a dictionary where no words can be formed on the grid."""
        grid = [["A", "B"], ["C", "D"]]
        dictionary = ["zoo", "python", "java"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        self.assertEqual([], solution) 

    def test_Jagged_Grid(self):
        """Test that a non-rectangular (jagged) grid is handled correctly."""
        grid = [["A", "B"], ["C", "D", "E"], ["F"]]
        dictionary = ["ab", "cde", "ade", "cdf"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()

        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["cde", "ade", "cdf"]])
        self.assertEqual(expected, solution)


class TestSuite_Complete_Coverage(unittest.TestCase):
    """Tests for complex paths and tricky word formations."""

    def test_Winding_Path(self):
        """Test a word that snakes around the grid."""
        grid = [
            ["A", "B", "C", "D"],
            ["L", "K", "J", "E"],
            ["M", "N", "I", "F"],
            ["P", "O", "H", "G"]
        ]
        dictionary = ["abcdefghijklnmpo", "wrong"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        
        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["abcdefghijklnmpo"]])
        self.assertEqual(expected, solution)
        
    def test_All_Directions(self):
        """Test that all 8 adjacent directions are checked."""
        grid = [["A", "B", "C"], ["H", "X", "D"], ["G", "F", "E"]]
        dictionary = ["xab", "xbc", "xcd", "xde", "xef", "xfg", "xgh", "xha"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        
        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["xab", "xbc", "xcd", "xde", "xef", "xfg", "xgh", "xha"]])
        self.assertEqual(expected, solution)
        
    def test_Cannot_Reuse_Tile(self):
        """Test that the same tile cannot be used twice in one word."""
        grid = [["T", "E"], ["S", "T"]]
        dictionary = ["test"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["test"]])
        self.assertEqual(expected, solution)


class TestSuite_Qu_and_St(unittest.TestCase):
    """Tests dedicated to the special 'Qu' and 'St' tiles."""

    def test_Simple_Qu_Case(self):
        """Test a simple word with the 'Qu' tile."""
        grid = [["Qu", "I"], ["E", "T"]]
        dictionary = ["quit", "quiet"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        
        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["quiet", "quit"]])
        self.assertEqual(expected, solution)

    def test_Simple_St_Case(self):
        """Test a simple word with the 'St' tile."""
        grid = [["A", "B"], ["St", "P"]]
        dictionary = ["stop", "stab"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        
        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["stab"]])
        self.assertEqual(expected, solution)

    def test_Qu_and_St_Combined(self):
        """Test a grid containing both 'Qu' and 'St' tiles."""
        grid = [["St", "A", "Y"], ["E", "Qu", "T"]]
        dictionary = ["stay", "quest", "eat"]
        mygame = Boggle(grid, dictionary)
        solution = mygame.getSolution()
        
        solution = sorted([x.upper() for x in solution])
        expected = sorted([x.upper() for x in ["stay", "quest", "eat"]])
        self.assertEqual(expected, solution)

if __name__ == '__main__':
    unittest.main()

