def duplicate_unidue(nums):
    seen =set()
    dup = set()
    for i in nums:
        if i not in seen:
            seen.add(i)
        else:
            dup.add(i)
    return list(dup)
lst = [1,2,3,4,1,2]
print(duplicate_unidue(lst))  
