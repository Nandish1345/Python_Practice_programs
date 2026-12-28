def majority(nums):
    highest = len(nums) // 2
    
    maj = 0
    
    for i in range(len(nums)):
        count=1
        for j in range(i+1, len(nums)):
            if nums[i] == nums[j]:
                count +=1
                
            if count >= highest:
                   maj=nums[i]
                   return maj


nums= list(map(int, input("Enter a number : ").split()))
print(majority(nums))

