def asteroidCollision(self, asteroids: List[int]) -> List[int]:
    s = []
    for aster in asteroids:
        while s and aster < 0:
            if s[-1] < 0: s.append(aster); break
            if abs(aster) > s[-1]: s.pop()
            elif abs(aster) < s[-1]: break
            else:
                s.pop()
                break
        else:
            s.append(aster)
        return s