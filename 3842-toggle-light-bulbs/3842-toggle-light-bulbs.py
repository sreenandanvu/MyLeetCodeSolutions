class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        seen=[]
        for r in range(len(bulbs)):
            if bulbs[r] in seen:
                seen.remove(bulbs[r])
            else:
                seen.append(bulbs[r])
        return sorted(seen)
        