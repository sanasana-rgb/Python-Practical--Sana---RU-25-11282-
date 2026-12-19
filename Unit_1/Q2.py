text = input("Enter a paragraph: ")
password = input("Enter password: ")

words = text.split()
print("Word count:", len(words))
print("Sentence count:", sum(text.count(x) for x in ".!?"))

upper = lower = digit = special = space = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digit += 1
    elif ch.isspace():
        space += 1
    else:
        special += 1

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digit)
print("Special symbols:", special)
print("Spaces:", space)

print("Palindrome words:")
for w in words:
    if len(w) > 1 and w.lower() == w[::-1].lower():
        print(w)

print("Reversed words:", [w[::-1] for w in words])

print("Masked paragraph:", text[:3] + "*" * max(0, len(text)-3))

score = 0
rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    " " not in password
]

for r in rules:
    if r:
        score += 1

print("Password strength:", score, "/5")
