class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        ans = []
        vowels = {'a', 'e', 'i', 'o', 'u'}
        prefix = [0] * (len(words) + 1)
        
        for i, word in enumerate(words) :
            isValid = 1 if (word[0] in vowels and word[len(word) - 1] in vowels) else 0
            prefix[i + 1] = prefix[i] + isValid
            
        for start, end in queries :
            ans.append(prefix[end + 1] - prefix[start])

        return ans