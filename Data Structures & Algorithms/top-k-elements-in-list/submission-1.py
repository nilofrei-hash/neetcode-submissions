class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        Objekt = {}
        frequenz = [[] for i in range(len(nums) + 1)]
        for i in range(len(nums)):
            if nums[i] in Objekt:
                Objekt[nums[i]] += 1
            else:
                Objekt[nums[i]] = 1 
        for zahl, häufigkeit in Objekt.items():
          frequenz[häufigkeit].append(zahl)
        
        
        Resultat = []

        for i in range(len(frequenz) - 1, -1, -1):
          for zahl in frequenz[i]:
            Resultat.append(zahl)

            if len(Resultat) == k:
                return Resultat
         
        
        