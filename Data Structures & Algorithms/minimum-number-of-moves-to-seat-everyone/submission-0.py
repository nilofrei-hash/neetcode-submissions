class Solution:
    def minMovesToSeat(self, seats: List[int], students: List[int]) -> int:
        seats.sort()
        students.sort()
        counter = 0
        for i in range(len(seats)):
            counter += abs(seats[i] - students[i])
        return counter 
        