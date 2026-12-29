# SDLC ---->Agile 
# SOLID
# ACID 

# class , object 

# ---------- Q1. Topic: Class and object ----------
# Question: Create a class, then call its method and variable.
# Answer: hello, 10
# What I learnt: An object accesses class members with a dot.
class new:
    x=10
    def display(self):
        print('hello')
obj =new()
obj.display()
print(obj.x)

# constructor 

# ---------- Q2. Topic: Constructor ----------
# Question: When does the constructor run?
# Answer: Each time an object is created
# What I learnt: It must be __init__ with two underscores on each side.
class newclass:
    def __init__(self): #constructor declration (called)
        print ("constructor allway execute first")
    def show(self):
        print('welcome to class')
obj = newclass()
print(obj)
obj.show()
obj1=newclass()



# ---------- Q3. Topic: Constructor with parameters (commented out) ----------
# Question: Store and show HOD details.
# Answer: Prints the three details passed in
# What I learnt: Arguments must be passed in the same order as the parameters.
# class HOD:
#     def _init_(self,name,mobile_no,email_id):
#         self.name= name 
#         self.email=email_id
#         self.mobile_no=mobile_no
#     def show(self):
#         print('name =',self.name)
#         print('age =',self.email)
#         print('rollno =',self.mobile_no)
# obj =HOD('arjun',20202022,"masterjja@gmail.com ")
# obj.show()


# instance variable  is object dependent 

# ---------- Q4. Topic: Instance variables ----------
# Question: Change a in one object. What do the others show?
# Answer: 20, 10, 10
# What I learnt: Each object has its own instance variables.
class new:
    def __init__(self):
        self.a=10
obj1=new()
obj2=new()
obj3=new()

obj1.a=20

print(obj1.a)
print(obj2.a)
print(obj3.a)


#satastic variable

# ---------- Q5. Topic: Static variables ----------
# Question: Change new.a. What do all objects show?
# Answer: 50, 50, 50
# What I learnt: A class variable is shared by all objects.
class new:
    a=10

def __init__(self):
    self.name="prashant"
obj1=new()
obj2=new()
obj3=new()
new.a=50
print(obj1.a)
print(obj2.a)
print(obj3.a)


# ---------- Q6. Topic: Static and instance variables ----------
# Question: Change the college name and one student name.
# Answer: All show HBD; only principal shows Ashish
# What I learnt: Change static variables through the class name.
class College:
    collegename = "Modern College"  # static variable (1 memory)

    def __init__(self):
        self.studentname = "prashant"  # instance variable (3 separate memory)

principal = College()  # object creation
teacher = College()
accountant = College()

print("principal=", principal.collegename, "....", principal.studentname)
print("teacher =", teacher.collegename, "....", teacher.studentname)
print("accountant=", accountant.collegename, "....", accountant.studentname)

College.collegename = "HBD"  # second way to add static variable

principal.studentname = "Ashish"

print("principal=", principal.collegename, "|", principal.studentname)
print("teacher =", teacher.collegename, "|", teacher.studentname)
print("accountant=", accountant.collegename, "|", accountant.studentname)



# static method ================================


# ---------- Q7. Topic: Static methods (commented out) ----------
# Question: Call methods without creating an object.
# Answer: Prints the personal and contact details
# What I learnt: @staticmethod needs no self.
class Student:
    # by using class name we can access static method

    @staticmethod  # decorator
    def get_personal_detail(firstname, lastname):
        print("your personal detail=", firstname, lastname)

    @staticmethod
    def contact_detail(mobil_no, rollno):
        print("your contact detail=", mobil_no, rollno)


Student.get_personal_detail("prashant", "jha")
Student.contact_detail(5456454646, 1001)



# ---------- Q8. Topic: Adding and deleting attributes ----------
# Question: What is in obj.__dict__?
# Answer: {'s_name': 'Manasvi', 's_rollno': 101, 's_branch': 'cs'}
# What I learnt: del removes an attribute; assignment adds one.
class Student:
    def __init__(self):
        self.s_name="Manasvi"
        self.s_rollno=101

    def getdata(self):
        self.s_mb =2828282828282

obj=Student()
obj.getdata()
del obj.s_mb
obj.s_branch ="cs"
print(obj.__dict__)


# ---------- Q9. Topic: Returning multiple values (commented out) ----------
# Question: Return add, sub, mul and div together.
# Answer: For 10 and 5: (15, 5, 50, 2.0)
# What I learnt: Multiple return values come back as a tuple.
# # WAP to return multiple value at a time

# ---------- Q10. Topic: Storing returned values (commented out) ----------
# Question: Save the returned values in a variable.
# Answer: For 10 and 5: (15, 5, 50, 2.0)
# What I learnt: The tuple can be stored and printed later.
def artimatic(val_1,val_2):
    add =val_1 + val_2
    sub =val_1 - val_2
    mul = val_1 * val_2
    did = val_1 / val_2
    return add,sub,mul,did

val_1=int(input("Enter Value 1:"))
val_2 = int(input("enter Value 1"))
print(artimatic(val_1,val_2)) #calling fun


def artimatic(val_1,val_2):
    add =val_1 + val_2
    sub =val_1 - val_2
    mul = val_1 * val_2
    did = val_1 / val_2
    return add,sub,mul,did

val_1=int(input("Enter Value 1:"))
val_2 = int(input("enter Value 1"))
result =artimatic(val_1,val_2) #calling fun
print("aritmatic result=",result)

#how many types of argument we pass in fun      
# keyword argument , positonal arg , default , variable number of arg 



# ---------- Q11. Topic: Positional arguments ----------
# Question: Print first and last name.
# Answer: manasvi, agarkar
# What I learnt: Order decides which parameter gets which value.
#1. positional argument 
def information(firstName ,lastName):
    print(firstName)
    print(lastName)

information("manasvi","agarkar")



# ---------- Q12. Topic: Passing variables (keyword section) ----------
# Question: Pass the names using variables.
# Answer: manasvi, Agarkar
# What I learnt: A keyword argument is written as information(lastName=..., firstName=...).
# keyword 
def information(firstName ,lastName):
    print(firstName)
    print(lastName)

firstName ='manasvi'
lastName='Agarkar'
information(firstName, lastName)


# ---------- Q13. Topic: Default arguments ----------
# Question: What prints with and without an argument?
# Answer: mumbai, pune, nashik
# What I learnt: The default is used when nothing is passed.
#default
def cityName(city='nashik'):
    print(city)
cityName('mumbai')
cityName('pune')
cityName()



# ---------- Q14. Topic: Variable-length arguments ----------
# Question: Pass any number of cities.
# Answer: ('pune', 'nagpur')
# What I learnt: *name collects the arguments into a tuple.
#variable length argument /variable number of arrgumnet 
def cityName(*name):
    print(name)
cityName('pune','nagpur')


# ---------- Q15. Topic: Conditions (commented out) ----------
# Question: Is the day a weekend or a weekday?
# Answer: saturday gives weekend; monday gives weekday
# What I learnt: day.lower() would avoid repeating cases.
#WAP to enter day name and check it is weekend or working 
day=input("enter day")
if day == "saturday" or day =="sunday" or day == "SATURDAY" or day=="SUNDAY":
    print("weekend")
else:
    print("weekday")


# ---------- Q16. Topic: Note counting (commented out) ----------
# Question: Break an amount into notes.
# Answer: For 288: 2x100, 1x50, 1x20, 1x10, 1x5, 1x2, 1x1
# What I learnt: // gives the count and % gives the remainder.
Amount=int(input("enter account"))
print("100 notes=",Amount //100)
print("50 notes=",(Amount %100)//50)
print("20 notes=",((Amount %100)%50)//20)
print("10 notes=",(((Amount %100)%50)%20)//10)
print("5 notes=",((((Amount %100)%50)%20)%10)//5)
print("2 notes=",(((((Amount %100)%50)%20)%10)%5)//2)
print("1 notes=",((((((Amount %100)%50)%20)%10)%5)%2)//1)


# ---------- Q17. Topic: String methods (commented out) ----------
# Question: Change the case of a string.
# Answer: lower, upper, swapcase, title and capitalize versions
# What I learnt: String methods return new strings.
s = "Python is a High level programming Language"
print(s.lower())
print(s.upper())
print(s.swapcase())
print(s.title())
print(s.capitalize())


# ---------- Q18. Topic: Character checks ----------
# Question: Is the input lowercase, uppercase, a digit or special?
# Answer: a: lowercase, A: uppercase, 5: digit, @: special
# What I learnt: isdigit() is needed because "5" == "5".lower().
#WAP to accept any one 

a=input("enter")
if a.islower():
    print("lowercase")
elif a.isupper():
    print("uppercase")
elif a.isdigit():
    print("digit")
else :
    print("special")