class WordDictionary:

    def __init__(self):
        self.Objekt = {}
        self.isEnd = False 
        

    def addWord(self, word: str) -> None:
        läufer = self  
        for char in word:
          if char in läufer.Objekt:
            läufer = läufer.Objekt[char]
          else:
            läufer.Objekt[char] = WordDictionary()
            läufer = läufer.Objekt[char]
        läufer.isEnd = True 

    def search(self, word: str) -> bool:
        def dfs(Index, Node):
            #Abbrech Bedinung 
            if Index == len(word):
                return Node.isEnd
           
            #Fals ein Punkt gefunden wird
            if  word[Index] == ".":
                Liste = []
                for i in Node.Objekt:
                    if dfs(Index + 1, Node.Objekt[i]):
                        return True
                return False 
            
            #Bei normalen Buchstaben
            else:
                if word[Index] not in Node.Objekt:
                    return False 
                return dfs(Index + 1, Node.Objekt[word[Index]])
        return dfs(0, self)

        
