class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        L, R = 0, len(people)-1
        boats = 0

        print(people)
        while L <= R:
            if people[L]+people[R] > limit:
                boats += 1
                print(people[R])
                R -= 1
            elif people[L]+people[R] <= limit:
                boats += 1
                print(people[L], people[R])
                L += 1
                R -= 1
            
        return boats