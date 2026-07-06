words = ["madam", "hello", "racecar", "python", "level", "world"]

for word in words:
    if list(word) == list(reversed(word)):
        print(f"{word} → ✅ Palindrome")
    else:
        print(f"{word} → ❌ Not Palindrome")