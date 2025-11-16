"""
You are given a Fibonacci function that is intentionally slow for larger values of n.

Your task:
1. Use Python's high-precision timer, time.perf_counter(), to measure how long it takes
   to compute fib(40).

   How to Use: perf_counter() returns a floating-point number representing a
   high-resolution timer.
   You typically call it BEFORE the code you want to measure and
   again AFTER it finishes, then compute the difference.

2. Print both the result of fib(40) and the total elapsed time.

"""
import time

def fib(n): # <- this function is slow for large values of n
    if n <= 1:
        return n
    return fib(n-1) + fib(n-2)
