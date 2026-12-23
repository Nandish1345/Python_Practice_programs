def anagram(s,t):
    
    if len(s) != len(t):
        return False
    
    for i in s:
        if s.count(i) != t.count(i):
            return False
    return True

s =input("Enter a word : ")
t = input("Enter a word : ")

print(anagram(s,t))