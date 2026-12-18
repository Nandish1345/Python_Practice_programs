# Store positive and negative numbers in separate lists.

# num =[1,-1,2,0,-4,45,-9]
# pos =[]
# neg =[]

# for i in range(len(num)):
#     if num[i]>0:
#         # pos.append(i)
#         pos+=[num[i]]
#     else:
#         # neg.append(i)
#         neg+=[num[i]]
        
# print(pos)
# print(neg)

# # Reverse a list without using reverse() or slicing.


num =[1,-1,2,0,-4,45,-9]
rev_num=[]
for i in range(len(num),0):
    rev_num.append(i)
print(rev_num)
    
