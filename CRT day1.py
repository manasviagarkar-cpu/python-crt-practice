# CRT Day 1: Arrays, Lists, Functions and Strings


# ---------- Q1. Topic: Arrays / Intersection ----------
# Question: Find the values present in both arrays, without duplicates.
# Answer: [2]
# What I learnt: "x in list" is O(n). A set gives average O(1) lookup,
# so this runs in O(n + m) time.
A = [1, 2, 2, 1]
B = [2, 2]
c = list(set(A) & set(B))
print(c)


# ---------- Q2. Topic: Arrays / Two pointers ----------
# Question: Move all zeros to the end, keeping the order of other numbers.
# Answer: [1, 3, 12, 0, 0]
# What I learnt: Removing items from a list while looping over it can skip
# elements. Swapping with two pointers is O(n) time and O(1) extra space.
A = [0, 1, 0, 3, 12]
pos = 0
for i in range(len(A)):
    if A[i] != 0:
        A[pos], A[i] = A[i], A[pos]
        pos += 1
print(A)


# ---------- Q3. Topic: Arrays / Common elements ----------
# Question: Which number appears in all three arrays?
# Answer: 3
# What I learnt: "and" combines membership checks across several lists.
A = [1, 2, 3]
B = [2, 3, 4]
C = [3, 4, 5]
for i in A:
    if i in B and i in C:
        print(i)


# ---------- Q4. Topic: Arrays / Counting ----------
# Question: Find the maximum number of consecutive 1s.
# Answer: 4
# What I learnt: Keep both the current streak and the best streak, otherwise
# only the last streak is reported.
A = [1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1]
count = 0
best = 0
for i in A:
    if i == 0:
        count = 0
    else:
        count += 1
        best = max(best, count)
print(best)


# ---------- Q5. Topic: Arrays / Nested loops ----------
# Question: For each position, find the product of all other elements.
# Answer: 6 3 2
# What I learnt: Nested loops solve this in O(n^2). Prefix and suffix
# products can do it in O(n).
A = [1, 2, 3]
B = []
for i in range(len(A)):
    p = 1
    for j in range(len(A)):
        if i != j:
            p *= A[j]
    B.append(p)
print(*B)


# ---------- Q6. Topic: List slicing / Rotation ----------
# Question: Rotate the array to the right by k positions.
# Answer: [4, 5, 1, 2, 3]
# What I learnt: k % n handles k larger than the array length.
arr = [1, 2, 3, 4, 5]
k = 2
k = k % len(arr)
print(arr[-k:] + arr[:-k])


# ---------- Q7. Topic: Extended slice assignment ----------
# Question: What happens if six values are assigned to a[::2]?
# Answer: ValueError, because the slice has only 5 positions.
# What I learnt: With a step slice, both sides must have the same length.
a = [1, 2, 3, 4, 5, 6, 7, 8, 9]
try:
    a[::2] = 10, 20, 30, 40, 50, 60
except ValueError as e:
    print("ValueError:", e)


# ---------- Q8. Topic: Negative step slicing ----------
# Question: What is a[3:0:-1]?
# Answer: [4, 3, 2]
# What I learnt: It starts at index 3, moves backwards and excludes index 0.
a = [1, 2, 3, 4, 5]
print(a[3:0:-1])


# ---------- Q9. Topic: Functions and mutability ----------
# Question: What do t and v[0] print after the function call?
# Answer: 3 44
# What I learnt: Changing a list inside a function changes the original list.
def func(value, values):
    value = 1
    values[0] = 44

t = 3
v = [1, 2, 3]
func(t, v)
print(t, v[0])


# ---------- Q10. Topic: 2D lists / pop() ----------
# Question: What does pop() return for each row?
# Answer: 4, 7, 11, 15
# What I learnt: pop() removes and returns the last element.
arr = [[1, 2, 3, 4],
       [4, 5, 6, 7],
       [8, 9, 10, 11],
       [12, 13, 14, 15]]
for i in range(4):
    print(arr[i].pop())


# ---------- Q11. Topic: Mutable default arguments ----------
# Question: What is printed by f(1), f(2), f(3)?
# Answer: [1]  then [1, 2]  then [1, 2, 3]
# What I learnt: A default list is created once and shared between calls.
def f(i, values=[]):
    values.append(i)
    print(values)

f(1)
f(2)
f(3)


# ---------- Q12. Topic: Shifting elements ----------
# Question: What is the array after shifting every element one step left?
# Answer: 2 3 4 5 6 6
# What I learnt: The last element stays duplicated because nothing replaces it.
arr = [1, 2, 3, 4, 5, 6]
for i in range(1, 6):
    arr[i - 1] = arr[i]
print(*arr)


# ---------- Q13. Topic: List indexing and slicing ----------
# Question: How do we access single items and parts of a list?
# Answer: See the comment beside each line.
# What I learnt: The stop index is excluded and -1 means the last item.
mylist = ["prashant", "Ashish", "komal", "ankush", "Ashish", 77, "sandip", 60.52, "prashant"]
print(mylist)
print(type(mylist))    # <class 'list'>
print(mylist[0])       # prashant
print(mylist[-1])      # prashant
print(mylist[2:5])     # ['komal', 'ankush', 'Ashish']
print(mylist[:5])      # first five items
print(mylist[1:])      # everything except the first item
print(mylist[1:8:2])   # ['Ashish', 'ankush', 77, 60.52]


# ---------- Q14. Topic: del, clear() and list() ----------
# Question: How do we delete items and convert a string to a list?
# Answer: del removes an item or a name, clear() empties the list,
# list() splits a string into characters.
# What I learnt: Using a name after "del name" raises NameError.
list2 = [50, 25.50, "prashant"]
del list2[2]
print(list2)           # [50, 25.5]
del list2
list2 = [50, 25.50, "prashant"]
list2.clear()
print(list2)           # []
print(list("prashant"))


# ---------- Q15. Topic: reverse(), sort(), aliasing, count(), pop() ----------
# Question: How do the common list methods behave?
# Answer: See the comment beside each line.
# What I learnt: reverse() and sort() change the list itself, and
# newlist = mylist does not make a copy.
mylist = [40, 30, 20, 10]
mylist.reverse()
print(mylist)          # [10, 20, 30, 40]
mylist = [44, 22, 77, 0, 9, 88]
mylist.sort()
print(mylist)          # [0, 9, 22, 44, 77, 88]
mylist.sort(reverse=True)
print(mylist)          # [88, 77, 44, 22, 9, 0]
newlist = mylist
print(id(mylist) == id(newlist))   # True
n = [1, 2, 3, 5, 5, 5, 1, 2, 4, 4, 6, 6, 6]
for x in range(1, 8):
    print(x, "appears", n.count(x), "times")
print([3, 4, 5, 6, 7].pop())       # 7


# ---------- Q16. Topic: String methods ----------
# Question: How can we change the case of a string?
# Answer: lower, upper, swapcase, title and capitalize.
# What I learnt: Strings are immutable, so each method returns a new string.
s = "Python is a High level programming Language"
print(s.lower())
print(s.upper())
print(s.swapcase())
print(s.title())
print(s.capitalize())


# ---------- Q17. Topic: String slicing ----------
# Question: How do we take parts of a string and reverse it?
# Answer: See the comment beside each line.
# What I learnt: [::-1] reverses a string.
name = "prashantjha"
print(name[0])         # p
print(name[-1])        # a
print(name[0:5])       # prash
print(name[1:])        # rashantjha
print(name[1:8:2])     # rsat
print(name[::-1])      # ahjtnahsarp