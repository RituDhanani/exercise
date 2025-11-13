number = [1, 2, 3, 4, 5]

result = list(map(lambda x: x * 2, filter(lambda n: n % 2 == 0, number)))

print(result)

