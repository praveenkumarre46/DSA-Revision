class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        lastplaced = -2
        buckets = 0
        n = len(hamsters)
        for i in range(n):
            if hamsters[i] == "H":
                if lastplaced == i - 1:
                    continue
                if i + 1 < n and hamsters[i + 1] == ".":
                    lastplaced = i + 1
                    buckets += 1
                elif i > 0 and hamsters[i - 1] == ".":
                    lastplaced = i - 1
                    buckets += 1
                else:
                    return -1
        return buckets