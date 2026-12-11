class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        seen = set()  # Remember numbers we've already passed

        for num in nums:
            if num in seen:  # Have I seen this number before?
                return True  # Yes, we found a duplicate

            seen.add(num)  # First time seeing it. Remember it.

        return False  # Checked every number without finding a repeat