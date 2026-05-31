class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams =dict()

        for str_entry in strs:
            sorted_str = "".join(sorted(str_entry))

            if anagrams.get(sorted_str, None) is None:
                anagrams[sorted_str] = []

            anagrams[sorted_str].append(str_entry)

        return [val for val in anagrams.values()]
            
            

        