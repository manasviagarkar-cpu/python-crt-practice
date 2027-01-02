'''                                     DSA 
 dsa ared differnt ways of organizing data on your computer, that can be used effectively 
 
 1.correctness
 2. efficiency 
 
 1.input             2,processing   3 output
  34,34,33,32,36    arranging        temp
  monday            sorting          mon 35 c
  tuesday           combining        tues 34 c
  wed                math            wed 33c
  thurs              operation       friday 36c
  fri
 
  raw data          proceing of data       final result 
                     that you want to do 
 

                   DATA STRUCTURES
                           |
             ┌─────────────┴─────────────┐
             |                           |
         PRIMITIVE                  NON-PRIMITIVE
             |                           |
     ┌───────┼────────┐          ┌───────┴────────┐
     |       |        |          |                |
  Integer  Float  Character    LINEAR         NON-LINEAR
             |                   |                |
          String          ┌──────┴──────┐     ┌───┴───┐
             |             |             |     |       |
          Boolean        STATIC       DYNAMIC Tree   Graph
                           |             |
                         Array      ┌────┼─────┐
                                    |    |     |
                                Linked  Stack Queue
                                 List
 '''

# ---------- Q1. Topic: Menu-driven calculator ----------
# Question: Add, subtract, multiply or divide until exit.
# Answer: Depends on the choice and numbers
# What I learnt: Functions and a while loop make a menu.
import sys
def add():
    v1=int(input("enter first value:"))
    v2=int(input("enter secound value:"))
    print("add",v1+v2)

def sub():
    v1=int(input("enter first value:"))
    v2=int(input("enter secound value:"))
    print("sub",v1-v2)
def mul():
    v1=int(input("enter first value:"))
    v2=int(input("enter secound value:"))
    print("mul",v1*v2)
def divd():
    v1=int(input("enter first value:"))
    v2=int(input("enter secound value:"))
    print("divd",v1/v2)

while True:
    print("1.add")
    print("2.sub")
    print("3.mul")
    print("4.divd")
    print("5.exit")
    choice=int(input("enter your choice :"))
    if choice ==1:
        add()
    elif choice ==2:
        sub()
    elif choice ==3:
        mul()
    elif choice ==4:
        divd()
    elif choice == 5:
        break



# ---------- Q2. Topic: Sorting a dictionary ----------
# Question: Sort by key, ascending and descending.
# Answer: {'a':1,'b':2,'c':3} then {'c':3,'b':2,'a':1}
# What I learnt: sorted() works on items().
##sort dictionary by key or value
s={'c':3,"b":2,"a":1}
by_key = dict(sorted(s.items()))
print(by_key)
by_key_desc = dict(sorted(s.items(), reverse=True))
print(by_key_desc)


# ---------- Q3. Topic: Swapping keys and values ----------
# Question: Reverse the dictionary.
# Answer: {3:'c', 2:'b', 1:'a'}
# What I learnt: A dictionary comprehension can swap them.
### reverse dictionary 
swapped = {v: k for k, v in s.items()}
print(swapped) 


# ---------- Q4. Topic: Common pairs ----------
# Question: Find pairs present in both dictionaries.
# Answer: {'a':1, 'c':3} (order may vary)
# What I learnt: items() supports set operations.
## find common key_value in two dictionaries
t={"a":1,"c":3 ,"d":4}
common = dict(s.items() & t.items())
print(common)



# ---------- Q5. Topic: Modulo ----------
# Question: -17 % 5 and 17 % -5?
# Answer: 3 and -3
# What I learnt: The result takes the sign of the divisor.
print(-17 % 5, 17 % -5)


# ---------- Q6. Topic: Membership ----------
# Question: What is printed?
# Answer: YES
# What I learnt: in and not in test membership.
items = [2, 4, 6]
if 4 in items and 5 not in items:
   print('YES')
else:
   print('NO')


# ---------- Q7. Topic: while loop ----------
# Question: What is the total?
# Answer: 6
# What I learnt: 3 + 2 + 1.
x = 3
total = 0
while x > 0:
   total += x
   x -= 1
print(total)


# ---------- Q8. Topic: String immutability ----------
# Question: Can s[0] be changed?
# Answer: No, TypeError
# What I learnt: Strings are immutable.
s = "code"
# s[0] = "C"   # TypeError
print(s)



# ---------- Q9. Topic: Aliasing ----------
# Question: What is a after b.append(3)?
# Answer: [1, 2, 3]
# What I learnt: a and b are the same list.
a = [1, 2]
b = a
b.append(3)
print(a)



# ---------- Q10. Topic: Return value ----------
# Question: What does result hold?
# Answer: Prints Hi, then None
# What I learnt: A function without return gives None.
def greet():
   print("Hi")
result = greet()
print(result)



###linear serch 


### time compelicity : to mearse the performaace of program 
''' Big O : it is a complexitythat is going to be less or equal to worst case               Big O  -O(n) 
    Big (big omega): it is a complexity that is going to be at least more than the best case Big (big omega) -(1)
    Big Theta it is a complexity that is within bounds of the worst and the best cases     Big Theta (n/2)    '''


''' O(1) -constant time 
array=[1,2,3,4,5] 
arry[0]// it takes constant time to access first element 

O(n)-linear time
array=[1,2,3,4,5]
for element in array :
     print(element)//linear since it is visiting every element of array

O(logN)- logaritmic time
arry=[1,2,3,4,5]
for i in range(0,len(arry),3):]
      print(array[index])
// logaritimic time sciencw it is visiting only some elemnt 


O(n^2)-quradtic time 
for i in arrary : 
     for y in range array:
         print(x,y)// looking at every index in the array twices

         

O(2^N)- Expoential time 
def fibonacci (n):
if n<=1:
    return n
    return fibonacci(n-1)+fibonacci(n-2) // double recursion in fibonacci 
'''


''' linear serach 

sudo code:
-create function with two parameters which are an array and a value
-loop through the array  and check if the current array element is equal to the value 
-if it is return the index at which the element is found 
- if the value is never found return -1  '''


# ---------- Q11. Topic: Linear search ----------
# Question: Find the index of 5.
# Answer: 4
# What I learnt: Worst case is O(n).
def linear_serach(array , value):   #-----O(1)
    for i in range(len(array)):#--------O(N)
        if array[i]==value: #------O(1)
            return i #---------O(1)
    return -1
array=[1,2,3,4,5,6,7]    #statr the execution ----O(1)
target =5#-----------O(1)
r=linear_serach(array,target)  # call by reference #----------O(1)
if r!=-1:#----------O(1)
    print(r)
else:
    print("not found")


''' total time complexity =O(1)+O(n)=O(n)'''




# ---------- Q12. Topic: Filter a range ----------
# Question: Print numbers between low and high.
# Answer: For "5 3 8" and 1,4,6,8,9: 4 6 8
# What I learnt: Convert input to int before comparing.
n,low,high=map(int,input().split())
a=[int(input()) for i in range(n)]
for i in a:
    if i>=low and i<=high:
        print(i , end=" ")


# ---------- Q13. Topic: Largest product ----------
# Question: Find the largest product of two entries.
# Answer: 90 (9 x 10)
# What I learnt: Use i != j, or an element can be multiplied by itself.
n=[7,9,-3,8,-6,-7,8,10]
max2=0
l=0
for i in range(0,len(n)-1):
    max=n[i]
    for j in range(0,len(n)):
        max2=max*n[j]
        if max2>l:
            l=max2
print(l)