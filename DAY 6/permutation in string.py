from collections import Counter

class Solution(object):
    def checkInclusion(self, s1, s2):
        k = len(s1)

        if k > len(s2):
            return False

        target = Counter(s1)
        window = Counter(s2[:k])

        if target == window:
            return True

        for i in range(k, len(s2)):
            window[s2[i]] += 1
            window[s2[i-k]] -= 1

            if window[s2[i-k]] == 0:
                del window[s2[i-k]]

            if target == window:
                return True

        return False