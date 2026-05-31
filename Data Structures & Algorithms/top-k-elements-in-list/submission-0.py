class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_counts = {}

        for num in nums:
            if num not in num_counts.keys():
                num_counts[num] =1
            else:
                num_counts[num] += 1

        num_counts_sorted = sorted(num_counts.items(), key=lambda item: item[1], reverse=True)

        return [count_entry[0] for count_entry in num_counts_sorted[:k]]
            

        