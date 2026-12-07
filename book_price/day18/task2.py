import io
import functools
from contextlib import redirect_stdout

def shout(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Capture the output of the function
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            func(*args, **kwargs)
        
        # Convert captured output to uppercase and print it
        output = buffer.getvalue().upper()
        print(output, end='')
    return wrapper

@shout
def greet():
    print("hello world")

# Test
greet()