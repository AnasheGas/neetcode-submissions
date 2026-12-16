class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anaList = {}
        for word in strs:
            if (tuple(self.makeAnaChar(word)) in anaList):
                anaList[tuple(self.makeAnaChar(word))].append(word)
            else:
                anaList[tuple(self.makeAnaChar(word))] = [word]
        ans = []
        for key in anaList:
            ans.append(anaList[key])
        return ans

    
    def makeAnaChar(self, word):
        alphaList = [0] * 26
        for i in range(len(word)):
            alphaList[ord(word[i]) - ord('a')] += 1
        return alphaList
