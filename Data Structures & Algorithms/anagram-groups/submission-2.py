class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strs_map: dict[str, list[str]] = dict()

        for str_entry in strs:
            unicode_value = "".join(sorted(str_entry))
            strs_map[unicode_value] = strs_map.get(unicode_value, [])
            strs_map[unicode_value].append(str_entry)

        return list(strs_map.values())

            
        