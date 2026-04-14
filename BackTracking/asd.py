mors = input()
binary = ""

for char in mors:
    if char == '.':
        binary += '0'
    elif char == '-':
        binary += '1'
binary = int(binary,2)
print(binary)
Hex = hex(binary)
print(Hex)
Hex = Hex.upper()
print(Hex)
result = Hex[2:]
print(result)

