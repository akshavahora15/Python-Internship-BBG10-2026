def filter_positive(numbers):
    for num in numbers:
        if num > 0:
            yield num

# Test
my_list = [3, -1, 7, -9, 0, 5, -2]

for value in filter_positive(my_list):
    print(value)