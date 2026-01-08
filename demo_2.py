values = [1, 2, "dog", 4, 5]
# list
print(values[0]) # 1

print(values[3]) # 4
print(values[-1]) # 5
print(values[1:3]) # 2, dog
values.insert(3, "cat") # [1, 2, 'dog', 'cat', 4, 5]
print(values)
values.append("horse") # [1, 2, 'dog', 'cat', 4, 5, 'horse']
print(values)

values[2] = "DOG" # updating

del values[0] # delete [2, 'DOG', 'cat', 4, 5, 'horse']
print(values)

# Tuple same as list data type, but immutable
value = (1, 2, 'dog', 4.5)
print(value[1])

# Dictionary
dictio = {"a":2, 4:"bcd", "c":"Hello"}
print(dictio[4])
print(dictio['c'])
