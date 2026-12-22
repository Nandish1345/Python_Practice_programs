
def twoSum(nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
  
        """
        li =[]
        for i in range(len(nums)):
            for j in range(i+1 ,len(nums)):
                if nums[i] + nums[j] == target:
                    # li.append(i)
                    # li.append(j)
                    return [i , j]

        return []

target = int(input("enter the target: "))
nums=list(map(int,input("Enter a numbers: ").split()))

print(twoSum(nums,target))
