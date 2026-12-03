stack = []
reversed_stack = []

numbers = [10, 20, 30, 40, 50]
for num in numbers:
    stack.append(num)
print(stack)

while len(stack) > 0:
    s = stack.pop()
    reversed_stack.append(s)
print(reversed_stack)
