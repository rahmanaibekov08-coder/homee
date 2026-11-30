s = input()
res = "".join(ch for ch in s if not ch.isdigit())
print(res)
