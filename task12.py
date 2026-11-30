parts = input().split()
a = float(parts[0])
op = parts[1]
b = float(parts[2])

if op == "+":
    res = a + b
elif op == "-":
    res = a - b
elif op == "*":
    res = a * b
elif op == "/":
    res = a / b

if res.is_integer():
    print(int(res))
else:
    print(res)
  
