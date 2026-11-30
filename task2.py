s = input()
vowels = set("aeiouAEIOU")
count = sum(1 for ch in s if ch.isalpha() and ch not in vowels)
print(f"Consonants = {count}")
