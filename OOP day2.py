

# ---------- Q1. Topic: String slicing ----------
# Question: What do the different slices of "Manasvi" give?
# Answer: Manasvi, anasvi, Manasv, Mns, Manas, v
# What I learnt: The stop index is excluded; negative indexes count from the end.
name="Manasvi"
#        -2-1
print (name[:]) # Manasvi
print (name[1:])#anasvi
print (name[:-1])#Manasv
print (name[0:6:2])#Mns
print (name[:5])#Manas
print (name[-2])#v



# ---------- Q2. Topic: Loops over strings ----------
# Question: Print the characters one per line, joined, and spaced.
# Answer: Manasvi, then M a n a s v i
# What I learnt: end controls what print() adds after each value.
for i in name:   # in is membership opertator  , not in  
    print(i)     # for loop is exit poin loop    entry point loop 
for i in name:  
    print(i, end="")  #Manasvi

for i in name:  
    print(i, end=" ")  #M a n a s v i 

print()

# ---------- Q3. Topic: Removing duplicates ----------
# Question: Keep only the first occurrence of each character.
# Answer: Mansvi
# What I learnt: "not in" skips characters already saved.
a = []

for i in name:
    if i not in a:
        a.append(i)

print("".join(a))


# ---------- Q4. Topic: Reversing with range() ----------
# Question: Print the string in reverse.
# Answer: ivsanaM
# What I learnt: range(n-1, -1, -1) counts down to index 0.
#reverse 
n=len(name)
for i in range(n-1,-1,-1):
    print(name[i],end="")



##

# ---------- Q5. Topic: Palindrome (loop) ----------
# Question: Is name a palindrome?
# Answer: Not Palindrome
# What I learnt: Build the reverse, then compare. Case matters.
rev=""
a=len(name)
for i in range(a):
    i=a-i-1
    rev += name[i]
print(rev)

if name == rev :
    print("Palindrome")
else:
    print("Not Palindrome")


# ---------- Q6. Topic: Palindrome (slicing) ----------
# Question: Is "racecar" a palindrome?
# Answer: palindrom (yes)
# What I learnt: B[::-1] reverses in one step.
B='racecar'
if B==B[::-1]:
    print("palindrom")
else:
    print("not palindrom")


# ---------- Q7. Topic: Counting ----------
# Question: Count the vowels and consonants in the name.
# Answer: 3 vowels, 4 consonants
# What I learnt: lower() handles capitals.
#check vowel and consonent 
consonent = 0
vowels=0
for i in name.lower():
    if i in "aeiou":
        vowels +=1
    else:
        consonent+=1
print(vowels)
print(consonent)


# ---------- Q8. Topic: Unique vowels (commented out) ----------
# Question: Find the unique vowels in an entered word.
# Answer: For "Manasvi": a and i, so 2
# What I learnt: A second list avoids counting repeats.
v=['a','e','i','o','u']
w=input("enter name")
found=[]
for i in w:
    if i in v:
        if i not in found:
            found.append(i)
print('found vovels',found)
print('unique vowels',len(found),'from the given word =',w)


# ---------- Q9. Topic: Special characters ----------
# Question: Count the special characters.
# Answer: 4
# What I learnt: "in" can test against a string of symbols.
s="gasgg54@#vscsd!s*"
count=0
for i in s:
    if i in "!@#$%^&*":
        count +=1
print(count)
