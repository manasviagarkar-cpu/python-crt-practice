# ---------- Q1. Topic: Date and time ----------
# Question: Print the current date and time.
# Answer: Current date and time (changes each run)
# What I learnt: format() accepts date codes such as %d and %H.
import datetime
date =datetime.datetime.now()
print("IT's now:{:%d/%m/%Y %H:%M:%S}".format(date))




# ---------- Q2. Topic: index() ----------
# Question: Find the first position of a value.
# Answer: 0, 1, 2, 3, 10
# What I learnt: index() returns only the first match.
val=[1,2,3,5,5,5,1,2,4,4,6,6,6]
print(val.index(1))
print(val.index(2))
print(val.index(3))

print(val.index(5))
print(val.index(6))


# ---------- Q3. Topic: List comprehension ----------
# Question: List the squares of 1 to 10.
# Answer: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# What I learnt: A comprehension builds a list in one line.
s=[i*i for i in range(1,11)]
print(s)


# ---------- Q4. Topic: List comprehension ----------
# Question: List the first five even numbers.
# Answer: [2, 4, 6, 8, 10]
# What I learnt: The expression decides each item.
s=[2*i for i in range(1,6)]
print(s)


# ---------- Q5. Topic: Conditional comprehension ----------
# Question: Keep only the even numbers.
# Answer: [2, 4, 6, 8, 10]
# What I learnt: if filters the items.
val2=[i for i in s if i%2==0]
print(val2)


# ---------- Q6. Topic: Dictionary comprehension ----------
# Question: Map numbers to their squares.
# Answer: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
# What I learnt: Use key:value inside braces.
squares = {x:x*x for x in range(1,6)}
print(squares)


# ---------- Q7. Topic: Dictionary comprehension ----------
# Question: Map numbers to their doubles.
# Answer: {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}
# What I learnt: Only the value expression changes.
doubles = {x:2*x for x in range(1,6)}
print(doubles)


# ---------- Q8. Topic: Multiple input ----------
# Question: Read two numbers and print the product.
# Answer: For 4 5: 20
# What I learnt: split() with unpacking reads two values.
a,b=[int(x) for x in input("Enter 2 numbers:").split()]
print("product is :",a*b)




# ---------- Q9. Topic: replace() on an empty string ----------
# Question: What does replacing in "" give?
# Answer: An empty line
# What I learnt: There is nothing to replace.
s=""
s1=s.replace("diff","easy")
print(s1)

# ---------- Q10. Topic: replace() ----------
# Question: Replace every a with b.
# Answer: bbbbbbbbbbbbbbb
# What I learnt: replace() returns a new string.
s="ababbababababab"
s1=s.replace("a","b")
print(s1)