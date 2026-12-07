import functools

def only_positive(func):
    @functools.wraps(func)
    def wrapper(a, b):
        if a < 0 or b < 0:
            print("Negative input not allowed")
            return None
        return func(a, b)
    return wrapper

@only_positive
def add(a, b):
    return a + b

# Test with positive inputs
print(add(5, 3))

# Test with negative input
print(add(5, -2))