class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # create a map sortedLetters-words with those letters
        # "act" -> ["act", "cat"] ...ecc
        mappa = {}
        for s in strs:
            sortedStr = "".join(sorted(s))
            if sortedStr not in mappa:
                words = [s]
                mappa[sortedStr] = words
            else:
                mappa[sortedStr].append(s)

    #[["hat"],["act", "cat"],["stop", "pots", "tops"]] 
        output = list(mappa.values())
        return output
