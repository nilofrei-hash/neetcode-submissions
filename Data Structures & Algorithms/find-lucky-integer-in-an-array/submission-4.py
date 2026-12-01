class Solution:
    def findLucky(self, arr: List[int]) -> int:
        Grösster = -1
        ohne_duplikate = list(dict.fromkeys(arr))
        for i in range(1, len(ohne_duplikate) + 1):
            if ohne_duplikate[i - 1] == arr.count(ohne_duplikate[i - 1]) and ohne_duplikate[i - 1] > Grösster:
                Grösster = ohne_duplikate[i - 1]
        return Grösster 