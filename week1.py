# Day 3: Variables, Data Types, and Input/Output

candidate_name = input("Enter your name: ")
track = "Juspay Hiring Challenge"
problems_solved = 5
accuracy = 100.0
is_ready = True

print(f"\nCandidate: {candidate_name} (type: {type(candidate_name).__name__})")
print(f"Track: {track}")
print(f"Problems Solved: {problems_solved} (type: {type(problems_solved).__name__})")
print(f"Accuracy: {accuracy}% (type: {type(accuracy).__name__})")
print(f"Ready for Week 2: {is_ready} (type: {type(is_ready).__name__})\n")


# Day 4: 5 Conditional & Loop Exercises

# Exercise 1: Largest of three numbers
a, b, c = 12, 45, 27
print("Ex 1 - Largest number:", max(a, b, c))

# Exercise 2: Check Leap Year
year = 2026
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(f"Ex 2 - Is {year} a leap year? {is_leap}")

# Exercise 3: First 5 multiples of 7
num = 7
table = [num * i for i in range(1, 6)]
print(f"Ex 3 - First 5 multiples of {num}:", table)

# Exercise 4: Count vowels in a string
text = "Juspay Hiring Challenge"
vowels = sum(1 for ch in text.lower() if ch in "aeiou")
print(f"Ex 4 - Vowels in '{text}': {vowels}")

# Exercise 5: Reverse a number using a while loop
n = 12345
rev = 0
temp = n

while temp > 0:
    rev = rev * 10 + (temp % 10)
    temp //= 10

print(f"Ex 5 - Reverse of {n}: {rev}")