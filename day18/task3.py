import functools

def count_calls(func):
    count = 0
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        nonlocal count
        count += 1
        print(f"Call #{count}")
        return func(*args, **kwargs)
    return wrapper

@count_calls
def display_menu():
    print("Displaying Menu...")

# Test - call 3 times
display_menu()
display_menu()
display_menu()