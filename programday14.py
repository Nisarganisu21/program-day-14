#Program to find sum of all element
#in a tuple

t=(10,20,30,40,50)
total=sum(t)
print("Sum of elements in tuple:",total)



#Program to find max and min in tuple
t=(23,5,89,12,77,3)
maximum=max(t)
minimum=min(t)
print("Maximum:",maximum)
print("Minimum:",minimum)


#Program to count frequency of an element in a list
lst=[10,20,10,30,10,40,20,10]
n=10
freg=lst.count(n)
print(f"Frequency of {n} is:{freg}")


#Program to rotate list to the left
lst=[1,2,3,4,5]
n=2  #number of times to rotate
for i in range (n):
    first=lst.pop(0)
    lst.append(first)
print("rotated list to the left:",lst)


#Program to rotate list to the right
lst=[1,2,3,4,5]
n=2  #number of times to rotate
for i in range (n):
    last=lst.pop()
    lst.insert(0,last)
print("rotated list to the right:",lst)




