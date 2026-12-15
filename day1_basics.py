#day 1 practice problems
#problem 1
marks = [45, 82, 60, 91, 33]
for m in marks:
  if m>50:
    print(m)

#problem 2
marks = [45, 82, 60, 91, 33]
count = 0
for m in marks:
  if m>50:
    count +=1
print(count)

#problem 3
marks = [45, 82, 60, 91, 33]
highest = marks[0]
#using for loop  to check every number from the list
for m in marks:
  #by using if condition we are finding the highest number
  if m>highest:
    #after finding the highest number m we are replacing highest with the m
    highest = m
print(highest)

#problem 4
marks = [45, 82, 60, 91, 33]
greater = 0
avg = 0 
count = 0
for i in marks:
  if i>50:
    count +=1
    greater +=i
avg = (greater/count)
print(avg)

#problem 5
nums = [12, 7, 9, 20, 34, 15, 8]
#prepare a even list
even = []
#create an empty odd list
odd = []
for i in nums:
  if i%2==0:
    even.append(i)
  else:
    odd.append(i)
print(even)
print(odd)
    
    
