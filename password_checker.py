password = input("Enter a password: ")

has_upper = False
has_lower = False
has_digit = False
has_special = False

special_chars = "!@#$%^&*()-_=+[]{}|;:',.<>?/"

for char in password:
    if char.isupper():
        has_upper = True

    if char.islower():
        has_lower = True

    if char.isdigit():
        has_digit = True

    if char in special_chars:
        has_special = True

score = 0

if len(password) >= 8:
    score += 1

if has_upper:
    score += 1

if has_lower:
    score += 1

if has_digit:
    score += 1

if has_special:
    score += 1

print("\nPassword Analysis")
print("------------------")

if len(password) >= 8:
    print("✓ Good length")
else:
    print("✗ Too short")

print("✓ Uppercase present" if has_upper else "✗ Uppercase missing")
print("✓ Lowercase present" if has_lower else "✗ Lowercase missing")
print("✓ Number present" if has_digit else "✗ Number missing")
print("✓ Special character present" if has_special else "✗ Special character missing")

if score <= 2:
    print("\nStrength: WEAK")
elif score <= 4:
    print("\nStrength: MEDIUM")
else:
    print("\nStrength: STRONG")