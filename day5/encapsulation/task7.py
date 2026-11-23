import time

class Timer:
    def __enter__(self):
        self.start_time = time.time()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        end_time = time.time()
        print(f"Time taken: {end_time - self.start_time:.4f} seconds")

with Timer():
    total = 0
    for i in range(1000000):
        total += i
    print("Loop done")