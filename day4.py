'''polymorphism 
polymorphism means having many forms
we can define polymorphism as the default as the ability of a message to be displayed in more than one form 
eg: a person in real world can perform many tasl at a time like at the same time can watch eat recive a call 

in c++   two types 
compile time polymorphism    eg : overloading 
runtime po;ymorhism overriding


method overloading :  a method having same name but diff arg  
 this type of method is called mrthod overloading  or function overloading
'''
'''in python method overlading is not possible 
if we are trying to declare multiple method with same name and 
different number of arguments then python will always consider only 
last method '''


# ---------- Q1. Topic: Method overloading ----------
# Question: Can Python overload methods?
# Answer: No. Only the last add() remains, so only add(10,20,30) works: 60
# What I learnt: A later method with the same name replaces the earlier one.
class arthmatic:
    def add(self,a):
        print(a)
    def add(self,a,b):
        print(a+b)
    def add(self,a,b,c):
        print(a+b+c)
obj=arthmatic()
# obj.add(10)      # TypeError
# obj.add(10,20)   # TypeError
obj.add(10,20,30) 


''' constructor overloading 
is not possible in python'''

 #Constructor Overloading

# ---------- Q2. Topic: Constructor overloading ----------
# Question: Can Python overload constructors?
# Answer: No. Only Arithmetic(2,2) works
# What I learnt: Only the last __init__ is used.
class Arithmetic:
    def __init__(self):
        print("There is no argument")
    def __init__(self,a):
            print("Passing one argument")
    def __init__(self,a,b):
            print("Passing two argument")

# obj = Arithmetic()     # TypeError
# obj = Arithmetic(10)   # TypeError
obj = Arithmetic(2,2)


'''operator overlading :
here operator overlading is same operator for multiple purpose is know as operator overlading 
here python as operator overlading.
eg:+operator can do addition and string concatenation in case of string data'''



# ---------- Q3. Topic: Operator overloading ----------
# Question: Add two objects with +.
# Answer: 3000
# What I learnt: __add__ defines what + does.
class deposite:
    def __init__ (self,cash):
        self.cash = cash
    def __add__(self,other):
        return self.cash + other.cash
d1=deposite(1000)
d2=deposite(2000)
print(d1+d2)


# ---------- Q4. Topic: String formatting ----------
# Question: Print marks in different formats.
# Answer: Marks, total 180, roll no 0007
# What I learnt: format(), f-strings and zfill().
print('subject marks:')
phy = 50
chem = 60
math = 70
print("physcis={} chem={} math={}".format(phy,chem,math))
print("physcis={0} chem={1} math={2}".format(phy,chem,math))
print("physcis={x} chem={y} math={z}".format(x=phy,y=chem,z=math))
total=phy+chem+math
print("total marks",f"{total}")
print("roll no=","7".zfill(4))




# ---------- Q5. Topic: Pairs with difference K ----------
# Question: Count pairs whose difference is K.
# Answer: For N=4, K=2, prices 1 3 5 7: 3
# What I learnt: Nested loops take O(n^2).
N = int(input())
K = int(input())
prices = list(map(int, input().split()))

count = 0

for i in range(N):
    for j in range(i + 1, N):
        if abs(prices[i] - prices[j]) == K:
            count += 1

print(count)

"""2.method overriding
>method overriding co relating with inheritance because here parent and child relationship comes under 
the consideration . in case of inheritance parent class property by default available for child class also that 
means child can also use parent property.
>eg- so suppose child is not happy wuth parent class property then child can redefine its own property as per
 the requirement , this is called as method overriding 
>overriding supports both method and constructor overriding"""



# ---------- Q6. Topic: Method overriding ----------
# Question: What do homeLoan_ROI() and carloan() print?
# Answer: 6.5% and 8%
# What I learnt: A child can redefine a parent method.
class Rbi:
    def homeLoan_ROI(self):
        print("home loan rate of interest=7.5%")
    def carloan(self):
        print("car loan rate of interest =8%")
class Sbi(Rbi):
    def homeLoan_ROI(self):
        print("home loan rate of interst=6.5%")
obj=Sbi()
obj.homeLoan_ROI()
obj.carloan()

### by calling super method we can exctue parent class in child class


# ---------- Q7. Topic: super() with a method ----------
# Question: Call the parent method from the child.
# Answer: 6.5%, 7.5%, then 8%
# What I learnt: super() reaches the parent class.
class Rbi:
    def homeLoan_ROI(self):
        print("home loan rate of interest=7.5%")
    def carloan(self):
        print("car loan rate of interest =8%")
class Sbi(Rbi):
    def homeLoan_ROI(self):
        print("home loan rate of interst=6.5%")
        super().homeLoan_ROI()
obj=Sbi()
obj.homeLoan_ROI()
obj.carloan()

 #child class is overriding

# ---------- Q8. Topic: super() with a constructor ----------
# Question: What prints when child() is created?
# Answer: child, father
# What I learnt: super().__init__() runs the parent constructor.
class father:
    def __init__(self):
        print("father")
class child(father):
    def __init__(self):
        print("child")
        super().__init__()
obj=child()

#  we use super methdo to call parent class

# ---------- Q9. Topic: Constructor without super() ----------
# Question: What prints now?
# Answer: child
# What I learnt: The parent constructor does not run by itself.
class father:
    def __init__(self):
        print("father")
class child(father):
    def __init__(self):
        print("child")
        
obj=child()


# ---------- Q10. Topic: continue ----------
# Question: Print pairs and skip i = 3.
# Answer: 1 5, 2 4, 4 2, 5 1
# What I learnt: continue jumps to the next iteration.
n=5
for i in range(1,n+1):
    if i==3:
        continue
    print(i," ",(n+1)-i)



# ---------- Q11. Topic: zip() ----------
# Question: Do the same using zip().
# Answer: 1 5, 2 4, 4 2, 5 1
# What I learnt: zip() pairs items from two sequences.
for i ,j in zip(range(1,6),range(5,0,-1)):
    if i ==3 and j==3:
        continue
    print(i," ",j)
        
'''An abstract class can be considered as a blueprint for other classes.
It allows you to create a set of methods that must be created within
any child classes built from the abstract class.
A class which contains one or more abstract methods is called an abstract class. 
An abstract method is a method that has a declaration but does not have an 
implementation. 

While we are designing large functional units we use an abstract class. 
When we want to provide a common interface for different implementations of a component, 
we use an abstract class.  '''

'''
Why use Abstract Base Classes :
By defining an abstract base class, 
you can define a common Application Program Interface(API) for a set of subclasses.
This capability is especially useful in situations where a third-party is going to provide implementations, 
such as with plugins, but can also help you when working in a large 
team or with a large code-base where keeping all classes in your mind
is difficult or not possible.'''

'''
    How Abstract Base classes work :
    By default, Python does not provide abstract classes. 
    Python comes with a module which provides the base for defining Abstract Base classes(ABC) 
    and that module name is abc. 
    ABC works by decorating methods of the base class as abstract and then registering 
    concrete classes as implementations of the abstract base. 
    A method becomes abstract when decorated with the keyword @abstractmethod. '''



# ---------- Q12. Topic: Abstraction ----------
# Question: Implement training() and placement().
# Answer: Each class prints its own messages
# What I learnt: A child must implement all abstract methods.
from abc import ABC, abstractmethod

class Help4code(ABC):  # abstract class

    @abstractmethod  # decorator
    def training(self):  # abstract method
        pass

    @abstractmethod  # abstract method
    def placement(self):
        pass


class Ashish(Help4code):  # SLH
    def training(self):
        print('C, C++, Java')

    def placement(self):
        print("Java placement")


class Ankush(Help4code):
    def training(self):
        print("Python | Django")

    def placement(self):
        print("Python placement students")
class prashant(Help4code):
    def training(self):
        print("machani learning")
    def placement(self):
        print("data science placement")

class Manasvi(Help4code):
    def training(self):
        print("workshop")
    def placement(self):
        print("hackthon")

obj=Ashish()
obj.training()
obj.placement()

obj1=Manasvi()
obj1.training()
obj1.placement()




# ---------- Q13. Topic: Abstraction (booking) ----------
# Question: Implement bookTicket() for three websites.
# Answer: A welcome message for each
# What I learnt: One interface, different implementations.
from abc import ABC, abstractmethod

class Irctc(ABC):  # abstract class
    @abstractmethod
    def bookTicket(self):  # abstract method
        pass


class MakeMyTrip(Irctc):
    def bookTicket(self):
        print("    =========================================")
        print("    Welcome To makemytrip.com")
        self.source = input("Enter a source station name")
        self.destination = input("Enter destination name")
        self.date = input("Enter date")
        print("    =========================================")


class GoIbibo(Irctc):
    def bookTicket(self):
        print("    Welcome To GOIBIBO")


class Yatra(Irctc):
    def bookTicket(self):
        print("    Welcome To Yatra.com")


m = MakeMyTrip()
m.bookTicket()

g = GoIbibo()
g.bookTicket()

y = Yatra()
y.bookTicket()





# ---------- Q14. Topic: while loop ----------
# Question: Print a string forward and backward.
# Answer: The characters in both directions
# What I learnt: Negative indexes read from the end.
#WAp to access each ch of string in forward and backward direction by using while loop?
s ="learning python is very easy !!!"
n=len(s)
i=0
print("forward direaction")
while i<n:
    print(s[i],end=' ')
    i+=1
print("backward")
i=-1
while i>=-n:
    print(s[i],end=' ')
    i=i-1


# ---------- Q15. Topic: Dictionary of students ----------
# Question: Store marks and search by name.
# Answer: Shows the marks, or Student Not Found
# What I learnt: get() can return a default value.
#WAP  to accept student name and markrs from 
# the keyboard and creates a dictionary .also display wstudent marks by taking student name as input 

n = int(input("Enter the number of students: "))
d = {}
for i in range(n):
    name = input("Enter Student Name: ")
    marks = input("Enter Student Marks: ")
    d[name] = marks
while True:
    name = input("Enter Student Name to get Marks: ")
    marks = d.get(name, -1)
    if marks == -1:
        print("Student Not Found")
    else:
        print("The Marks of", name, "are", marks)
    option = input("Do you want to find another student marks [Yes|No]: ")
    if option == "No":
        break
print("Thanks for using our application")



# ---------- Q16. Topic: Even and odd positions ----------
# Question: Print characters at even and odd indexes.
# Answer: For "python": p,t,o and y,h,n
# What I learnt: Step by 2 with a while loop.
# wap to to know the even odd position of char 
s=input()
i=0
print("char at even ")
while i<len(s):
    print(s[i],end=',')
    i=i+2
print()
print("char at odd position:")
i=1
while i <len(s):
    print(s[i],end=',')
    i=i+2


# ---------- Q17. Topic: Row maximum ----------
# Question: Find the largest value in each row.
# Answer: 333, 232, 764
# What I learnt: max() works on each row.
A=[[100,198,333,323],
   [122,232,221,111],
   [223,565,245,764]]
for i in A:
    print(max(i))




# ---------- Q18. Topic: Row maximum without max() ----------
# Question: Do it with loops.
# Answer: [333, 232, 764]
# What I learnt: Compare each item with the current largest.
newlist=[]
for i in range(3):
    j=0
    max=A[i][j]
    for j in range(4):
        c_max = A[i][j]
        if max < c_max:
            max =c_max
    newlist.append(max)
print(newlist)

''' Encapsulation

Encapsulation is a process of protecting the data and functionality of a class in a single unit.
This mechanism is often used to protect the data of an object from other objects. It’s one
 of the fundamental principles in any programming language that supports object-oriented programming.
We can protect the variables in the class by marking them as private.
We need to add two underscores as a prefix to make a variable private.
Once we make a variable as private, we can’t access them directly from the objects of that class.
Now, let’s see how to create private variables:'''


#__var (__double underscore=>private)
#_var(_underscore=>public)