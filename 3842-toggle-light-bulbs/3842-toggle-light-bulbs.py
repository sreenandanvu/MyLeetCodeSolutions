class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        seen=set()
        for r in range(len(bulbs)):
            if bulbs[r] in seen:
                seen.remove(bulbs[r])
            else:
                seen.add(bulbs[r])
        return sorted(list(seen))
        