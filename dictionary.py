# Dictionaries, Type Casting, Operators, Loops and Conditions


# ---------- Q1. Topic: Tuple keys ----------
# Question: What is a[4, 5]?
# Answer: 3
# What I learnt: A tuple can be a key. a[4, 5] means a[(4, 5)].
# If the keys were 'a', 'b', 'c', then a['a', 'b'] would raise KeyError.
a = {(1, 2): 1, (2, 3): 2, (4, 5): 3}
print(a[4, 5])


# ---------- Q2. Topic: Counting with a dictionary ----------
# Question: What is len(fruit)?
# Answer: 3
# What I learnt: Keys are case-sensitive: 'Apple' and 'apple' differ.
fruit = {}

def addone(index):
    if index in fruit:
        fruit[index] += 1
    else:
        fruit[index] = 1

addone('Apple')
addone('Banana')
addone('apple')
print(len(fruit))


# ---------- Q3. Topic: int and string keys ----------
# Question: What is the sum of the values?
# Answer: 4
# What I learnt: 1 and '1' are different keys.
arr = {}
arr[1] = 1
arr['1'] = 2
arr[1] += 1
print(arr)
print(sum(arr.values()))


# ---------- Q4. Topic: float keys ----------
# Question: What is the sum when the keys are 1, '1' and 1.1?
# Answer: 7
# What I learnt: 1.1 is a separate key from 1.
arr = {}
arr[1] = 1
arr['1'] = 2
arr[1.1] = 4
print(arr)
print(sum(arr.values()))


# ---------- Q5. Topic: Equal keys ----------
# Question: What is the sum when the keys are 1, '1' and 1.0?
# Answer: 6
# What I learnt: 1 == 1.0, so 1.0 overwrites the value stored at key 1.
arr = {}
arr[1] = 1
arr['1'] = 2
arr[1.0] = 4
print(arr)
print(sum(arr.values()))


# ---------- Q6. Topic: Several tuple keys ----------
# Question: What is the sum of the values?
# Answer: 30
# What I learnt: (1, 2, 3) and (1, 2) are different keys.
arr = {(1, 2, 3): 8, (4, 2, 1): 10, (1, 2): 12}
print(sum(arr.values()))


# ---------- Q7. Topic: Sorting dictionary keys ----------
# Question: Print the values in the order of the sorted keys.
# Answer: 96, 98, 97 (keys in order a, b, c)
# What I learnt: sorted(dictionary) returns a sorted list of its keys.
marks = {'c': 97, 'a': 96, 'b': 98}
for key in sorted(marks):
    print(marks[key])


# ---------- Q8. Topic: id() ----------
# Question: What does id() return?
# Answer: A unique number identifying the object (its memory address in CPython).
# What I learnt: The number can differ on each run.
var = 5
print(id(var))


# ---------- Q9. Topic: Type casting ----------
# Question: How do int(), float(), complex() and bool() convert values?
# Answer: See the printed output.
# What I learnt: + adds numbers but joins strings. 0 is False, other numbers
# are True. complex("name") raises ValueError.
print(2 + 2)
print('2' + '2')
for value in [3.14, True, False, "4"]:
    print(int(value))
for value in [3, True, False, 4.22, "3"]:
    print(float(value))
for value in [3, 12.5, True, False, "3", "3.6"]:
    print(complex(value))
print(complex(5, -3))
print(complex(True, False))
for value in [0, 15, 3.14]:
    print(bool(value))


# ---------- Q10. Topic: Removing spaces ----------
# Question: How do we remove extra spaces from a string?
# Answer: rstrip() right side, lstrip() left side, strip() both sides.
# What I learnt: Cleaning input avoids failed comparisons.
language = "  python  "
print(repr(language.rstrip()))
print(repr(language.lstrip()))
print(repr(language.strip()))


# ---------- Q11. Topic: Comparison operators ----------
# Question: Compare the lists x, y and z.
# Answer: True, False, True
# What I learnt: == compares the contents of lists.
x = ['a', 'b', 'c']
y = ['a', 'b', 'c']
z = [1, 2, 3, 4]
print(x == y)
print(x == z)
print(x != z)


# ---------- Q12. Topic: Arithmetic operators ----------
# Question: Evaluate the three expressions.
# Answer: 160.0, 40.0, 110.0
# What I learnt: / always gives a float, and brackets set the order.
a, b, c, d = 50, 30, 20, 10
print((a + b) * c / d)
print((a - b) * (c / d))
print(a + (b * c) / d)


# ---------- Q13. Topic: Loops ----------
# Question: Print the multiplication tables from 2 to 20.
# Answer: Each column is one table.
# What I learnt: A nested loop avoids repeating code, and the correct loop
# variable must be used inside the loop.
for start, end in [(2, 10), (11, 20)]:
    for i in range(1, 11):
        for table in range(start, end + 1):
            print(i * table, end="\t")
        print()
    print()


# ---------- Q14. Topic: Conditions and input ----------
# Question: Accept three paper marks (out of 100), display total and
# percentage. Eligible if percentage >= 65 and gender is male.
# Answer: For 70, 80, 90 and male: 240, 80.0, Eligible
# What I learnt: input() returns a string, so convert marks with int().
p1 = int(input("enter paper 1: "))
p2 = int(input("enter paper 2: "))
p3 = int(input("enter paper 3: "))
total = p1 + p2 + p3
per = total / 3
print(total)
print(per)
gender = input("gender: ")
if per >= 65 and gender.strip().lower() == "male":
    print("Eligible")
else:
    print("Not Eligible")