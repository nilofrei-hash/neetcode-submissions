class PrefixTree:

    def __init__(self):
        self.Objekt = {}
        self.isEnd = False  
        

    def insert(self, word: str) -> None:
      current = self

      for char in word:
        if char not in current.Objekt:
            current.Objekt[char] = PrefixTree()
        current = current.Objekt[char]
      current.isEnd = True 
            


    def search(self, word: str) -> bool:
      current = self

      for char in word:
        if char not in current.Objekt:
            return False

        current = current.Objekt[char]
      return current.isEnd

   

        

    def startsWith(self, prefix: str) -> bool:
      current = self 
      for char in prefix:
        if char not in current.Objekt:
            return False
        current = current.Objekt[char] 
      return True  

        
        