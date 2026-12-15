#Create a tuple of 5 fruits and print each fruit using a loop.
fruts=("apple","mango","banana","pineapple")
for fruit in fruts :
    print(fruit)


#Find the number of occurrences of a given element using count().
fruits=("apple","apple","mango","banana","pineapple")
print(fruits.count("apple"))



#Find the index of a particular element.
fruits=("apple","apple","mango","banana","pineapple")
print(fruits.index("pineapple"))



#Convert a tuple into a list, modify it and convert it back into a tuple.
numbers = (10, 20, 30, 40, 50)
list=list(numbers)
print(list.index(20))
list[1]=25
list.append(65)
print(tuple(list))


#Find the largest and smallest numbers in a tuple without using max() or min().
#max
numbers = (78,10, 20, 30, 40,65, 50)
maximum=numbers[0]
for num in numbers:
    if num>maximum:
        maximum=num
print(f"the largest number is {maximum}")
#min
minimum=numbers[0]
for num in numbers:
    if num<minimum:
        minimum=num

print(f'your min value is {minimum}')

