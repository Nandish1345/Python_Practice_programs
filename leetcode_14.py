def longestCommonPrefix(strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        
        strs.sort()
        first=strs[0]
        last=strs[len(strs)-1]
        pre=""

        for i in range(len(first)):
            if first[i] == last[i]:
                pre+=first[i]
            else:
                break
        return pre

strs=list(input("Enter a word: ").split())
# nums=list(map(int,input("Enter a numbers: ").split()))
print(longestCommonPrefix(strs))
