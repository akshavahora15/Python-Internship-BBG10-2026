import functools

def greet_with(name):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            print(f"Hello, {name}! Before execution")
            result = func(*args, **kwargs)
            print(f"Goodbye, {name}! After execution")
            return result
        return wrapper
    return decorator

@greet_with("Student")
def show_report():
    print("Generating report...")

# Test
show_report()