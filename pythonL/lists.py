nums=[1,2,3,6,1,4,5,6,9]
dup=[]

for num in nums:
    if num not in dup:
        dup.append(num)
print(dup) 


#Reverse a list without using reverse() or slicing.
for num in range(len(nums)-1,-1,-1) :
    print(nums[num]) 