# num = int(input("Enter a number : "))

# for i in range(1,11):
#     print(f"{num} * {i} = {num * i}")

# str= "python"

# count =0

# for i in str:
#     if i not in "aeiou":
#         count+=1
        

# print(count)
# 6. Count uppercase and lowercase letters in a string.
name= input("Entar anything")

upper=0
lower=0

special=""
num=""
uppercase = " "
lowercase = " "

for i in name:
    if i >= "A" and  i<= "Z":
        upper +=1
        uppercase+=i
    elif i>='a' and i<='z':
        lower +=1
        lowercase +=i
    elif i>='0' and i<='9':
        num+=i
    else:
        special+=i
        
            
            
print(upper)
print(lower)

print(uppercase)
print(lowercase)
print(num)
print(special)