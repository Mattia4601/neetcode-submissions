class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        # one dictionary for each string
        countingDict1 = {}
        countingDict2 = {}

        # iterating the strings to get the dictionaries
        # character - number of occurrencies
        for ch in s:
            countingDict1[ch] = countingDict1.get(ch, 0) + 1
        
        for ch in t:
            countingDict2[ch] = countingDict2.get(ch, 0) + 1

        if countingDict1.keys() != countingDict2.keys():
            return False
        
        for key, val in countingDict1.items():
            if key not in countingDict2:
                return False
            else:
                if countingDict1[key] != countingDict2[key]:
                    return False
        
        return True