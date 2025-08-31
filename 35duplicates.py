from collections import Counter

def find_duplicates(nums):
    counts = Counter(nums) 
    duplicates = [num for num, count in counts.items() if count > 1]  
    return duplicates

nums = list(input("list:").split())
print(find_duplicates(nums))  
