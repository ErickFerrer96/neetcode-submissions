class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        auxStack = []

        for asteroid in asteroids:
            alive = True
            while auxStack and asteroid < 0 and auxStack[-1] > 0 and alive:
                if -asteroid == auxStack[-1]:
                    auxStack.pop()
                    alive = False
                elif auxStack[-1] < -asteroid:
                    auxStack.pop()
                else:
                    alive = False
                
            if alive:
                auxStack.append(asteroid)

        
        return auxStack
    