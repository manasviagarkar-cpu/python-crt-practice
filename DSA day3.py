# ---------- Q1. Topic: Max and min ----------
# Question: Find the largest and smallest element.
# Answer: 6 and 1
# What I learnt: Start with the first element and compare the rest.
#max and min in arr
arr=[1,2,3,4,5,6]
max=arr[0]
min=arr[0]
for i in arr:
    if i > max:
        max = i
    if i < min:
        min =i
print(max)
print(min)



# ---------- Q2. Topic: Second largest ----------
# Question: Find the second largest element.
# Answer: 8
# What I learnt: After sorting, index -2 is second largest (if the largest is not repeated).
# secound largest element 
mylist=[7,5,3,8,9,2,4]
mylist.sort()
print(mylist[-2])


# ---------- Q3. Topic: Remove duplicates ----------
# Question: Remove duplicates and keep the order.
# Answer: [2, 6, 7, 4, 5]
# What I learnt: Add an item only if it is not already saved.
#remove dupilcate 
a=[2,6,7,2,4,5,7]
b=[]
for i in a:
    if i not in b:
        b.append(i)
print(b)


# ---------- Q4. Topic: Counting ----------
# Question: Count non-negative and negative values.
# Answer: 4 and 3 (0 is counted with positives)
# What I learnt: if/else splits values into two counts.
#countnegative and postive vale 
a=[3,-2,7,-1,0,5,-4]
countp=0
countn=0
for i in a:
    if i >= 0:
        countp+=1
    else:
        countn+=1
print(countp)
print(countn)



# ---------- Q5. Topic: Number square ----------
# Question: Print a 3x3 square with the row number.
# Answer: Rows of 1, 2, 3
# What I learnt: The outer loop is rows, the inner loop is columns.
#pattern problem 

for i in range(1,4):#-----row
    for j in range(1,4):#-----colums
        print(i,end=" ")
    print()

#

# ---------- Q6. Topic: Larger number square ----------
# Question: Print a 5x5 square with the row number.
# Answer: Rows of 1 to 5
# What I learnt: Changing n changes the size.
n=5
for i in range(1,n+1):
    for j in range(1,n+1):
        print(i,end=" ")
    print()



# ---------- Q7. Topic: Alphabet square ----------
# Question: Print A to E on every row.
# Answer: A B C D E, five times
# What I learnt: chr(65) is A. Use j for the inner loop to avoid confusion.
## a–z spans ASCII decimal codes 97–122
#A–Z spans 65–90
# 
# Python, chr() is a built-in function that converts an integer (a Unicode code point) into its corresponding single-character string.
n=5
for i in range (1,n+1):
    for i in range(1,n+1):
        print(chr(64+i),end=" ")
    print()


# ---------- Q8. Topic: Reverse number square ----------
# Question: Print rows from 5 down to 1.
# Answer: Rows of 5, 4, 3, 2, 1
# What I learnt: n+1-i reverses the row number.
for i in range(1,n+1):#-----row
    for j in range(1,n+1):#-----colums
        print(n+1-i,end=" ")
    print()


# ---------- Q9. Topic: Star triangle ----------
# Question: Print a right-angled triangle of stars.
# Answer: 1 to 5 stars per row
# What I learnt: range(1, 1+i) prints i items in row i.
#right angle triangle
for i in range(1,n+1):#-----row
    for j in range(1,1+i):#-----colums
        print("*",end=" ")
    print()


# ---------- Q10. Topic: Letter triangle ----------
# Question: Print one letter per row, repeated.
# Answer: A, B B, ... E E E E E
# What I learnt: The row number selects the letter.
for i in range(1,n+1):#-----row
    for j in range(1,1+i):#-----colums
        print(chr(64+i),end=" ")
    print()



# ---------- Q11. Topic: Letter triangle (second attempt) ----------
# Question: Print the letter triangle again.
# Answer: Same as Q10
# What I learnt: Practising again helps fix the pattern.
n=5

# ---------- Q12. Topic: Number pyramid ----------
# Question: Print a centred number pyramid.
# Answer: 1, 2 2, up to 5 5 5 5 5
# What I learnt: Leading spaces are n-i.
for i in range(1,n+1):#-----row
    for j in range(1,1+i):#-----colums
        print(chr(64+i),end=" ")
    print()


for i in range(1,n+1):#-----row
    print(" "*(n-i),end=" ")
    for j in range(1,1+i):#-----colums
        print(i,end=" ")
    print()



# ---------- Q13. Topic: Star pyramid ----------
# Question: Print a centred star pyramid.
# Answer: 1 to 5 centred stars
# What I learnt: Spaces decrease as stars increase.
###### imp 
for i in range(1,n+1):#-----row
    print(" "*(n-i),end=" ")
    for j in range(1,1+i):#-----colums
        print("*",end=" ")
    print()

""" extending property from one class to another class is called in inheritance 
INHERITANCE
Extending property from one class to another class is called inheritance.
1.Base class: A class which inherits its property to another is called base class or parent class.
2.Derived class: A class in which properties are inherited called as derived class or child class.
"""

'''class A
      |
      v
    class B '''


# ---------- Q14. Topic: Single inheritance ----------
# Question: Let Student use a College method.
# Answer: Sipna College, name and branch
# What I learnt: A child class gets the methods of its parent.
# Single level inheritance


# ---------- Q15. Topic: Multilevel inheritance ----------
# Question: Use College, Student and Exam together.
# Answer: College, student details and three subjects
# What I learnt: Inheritance passes down through each level.
class College:  # parent class
    def college_name(self):  # member function of college
        print("Sipna College")


class Student(College):  # child class
    def student_info(self):  # member function
        print("Name: Manasvi Agarkar")
        print("Branch: AI-DS")


obj = Student()  # object create child class
obj.college_name()
obj.student_info()


#

#
class College:  # parent class
    def college_name(self):  # member function of college
        print("Sipna College")


class Student(College):  # child class
    def student_info(self):  # member function
        print("Name: Manasvi Agarkar")
        print("Branch: AI-DS")
class Exam(Student):
    def subject(self):
        print("subject1:Designe engineering")
        print("subject2:math")
        print("subject3:C-language")


obj = Exam() # object create child class
obj.college_name()
obj.student_info()
obj.subject()



# ---------- Q16. Topic: Multiple inheritance ----------
# Question: Check pass or fail using marks from three parents.
# Answer: For 50,50,50,50,25,45: pass
# What I learnt: input() in a class body runs when the class is defined.
# Multiple inheritance

class SubjMarks:  # class-1
    math = int(input("Enter paper marks of math :"))
    de = int(input("Enter paper marks of design engineering :"))
    c = int(input("Enter paper marks of c language :"))
    english = int(input("Enter paaper marks of english :"))

# parent class -1

class PractMarks:  # class-2
    pract = int(input("Enter practicals marks of c language :"))

class cc:
    cc=int(input("Enter practicals marks of cc language :"))

# parent class -2

class Result(SubjMarks, PractMarks ,cc):  # child class

    # print("if student pass in both = subject and practical paper then pass")

    def total(self):
        if self.math >= 40 and self.de >= 40 and self.c >= 40 and self.english >= 40 and self.pract >= 20 and self.cc>=40:
            print("pass")
        else:
            print("fail")


# ---------- Q17. Topic: Total marks ----------
# Question: Add all the marks.
# Answer: For 50,50,50,50,25,45: 270
# What I learnt: Another child class can reuse the same parents.
class add(SubjMarks, PractMarks ,cc):
    def add(self):
        add=self.math + self.de+self.c+self.english+self.pract+self.cc
        print(add)

obj = Result()
obj.total()
obj=add()
obj.add()



# ---------- Q18. Topic: Swapping numbers ----------
# Question: Swap a and b without a third variable.
# Answer: 5 and 4
# What I learnt: In Python, a, b = b, a is simpler.
# swap
a=4
b=5
a=a+b #4+5=9
b=a-b #9-5=4
a=a-b #9-4=5
print(a)
print(b)



# ---------- Q19. Topic: Adjacent differences ----------
# Question: Sum the absolute differences of neighbours.
# Answer: For 1, 5, 2: 7
# What I learnt: abs() gives the positive difference.
n=int(input())
arr=[]
for i in range(n):
    var = int(input())
    arr.append(var)
print(arr)
sum =0
for i in range(len(arr)-1):
    if arr[i+1] in arr:
        sum+=abs(arr[i]-arr[i+1])
print(sum)
##


# ---------- Q20. Topic: Adjacent differences (one-line input) ----------
# Question: Same problem, with all numbers on one line.
# Answer: For 1 5 2: 7
# What I learnt: map() and split() read many numbers at once.
n = int(input())

arr = list(map(int, input().split()))

total = 0

for i in range(n - 1):
    total += abs(arr[i] - arr[i + 1])

print(total)