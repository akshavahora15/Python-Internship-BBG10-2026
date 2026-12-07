def natural_numbers():
    num = 1
    while True:
        yield num
        num += 1

# Extract first 8 numbers
gen = natural_numbers()

for _ in range(8):
    print(next(gen))