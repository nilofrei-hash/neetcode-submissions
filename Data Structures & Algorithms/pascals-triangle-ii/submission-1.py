class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        def pascal(Array, Counter):
          if Counter == 0:
            return Array
          Resultat = [1]
          for i in range(1, len(Array)):
            Resultat.append(Array[i - 1] + Array[i])
          Resultat.append(1)
          return pascal(Resultat, Counter - 1)
        return pascal([1], rowIndex)