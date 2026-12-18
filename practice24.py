# for i in range(1,6):
#     print(i)

# names = ["nandis", "Bhgya", "gangadhar","amrutha"]

# for i in names:
#     print(i)

# nums =[1,3,5,6,7]

# #Comprensive list
# squres = [num ** 2 for num in nums]

# print(squres)

# By using range
# numbers = [ num**2 for num in range(1,6)]
# print(numbers)


# By using normal for loop and using append
# nums =[2,4,6,8,9]

# square =[]

# for num in nums:
#     square.append(num ** 2)
    
# print(square)

#Even number using comprensive way
# nums= [1,2,3,4,5,6,7,8,9]

# even_num = ["odd" if num%2!=0 else "Even" for num in range(1,10) ]
# print(even_num)

#  normal Nestd for loop
# pairs =[]
# count =0

# for x in [1,2,3]:
#     for y in [10,20]:
#         for z in [100,200]:
#          pairs.append((x,y,z))
#          count= count+1
        
# print(pairs)
# print(count)

# Nested comprehension for loop 
# pairs=[ 
#        (x,y,z)
       
#        for x in [1,2]
#        for y in [10,20]
#        for z in [100,200]
       
#        ]

# print(pairs)

#MUltiplication
# multi= [
#     f"{x} * {y} = {x*y}"
#     for x in [4]
#     for y in range(1,11)
# ]

# print(multi)

# Flatten a Matrix
# matrix = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]

# Flatten = [
#     ch
#     for row in matrix
#     for ch in row
#     if ch % 2 ==  0
# ]

# print(Flatten)

#Use of While Loop

# To find a number in list 

# nums= [ 10,2,30 ,40 ,50]

# index =0

# while index < len(nums):
#     if nums[index]==40:
#         print(f"Number found at index : {index}")
#         break
#     index +=1
    
# count = 0

# while count <=5:
#     if count == 3:
#         count +=1
#         continue
    
#     print(count)
#     count += 1 

# Repeat until the user enters exit

# while True:
#     Mes = input("Enter a message or (exit)") 
    
#     if Mes == "exit":
#         print("Loop Stopped")
#         break
    
#     print(f"You Entered :{Mes}")

# for row in range(5):
#     for col in range(5):
        
#         print("*",end=" ")
        
#     print()

for row in range(1,6):
    for col in range(row):
        print("*" , end =" ")

    print()

