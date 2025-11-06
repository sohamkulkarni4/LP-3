def fibonacci_iterative(n):
    """
    Time complexity : O(n)
    Space complexity : O(1)
    """
    step = 0
    if n==0:
        step += 1
        return 0 , step
    elif n==1:
        step += 1
        return 1 , step
    else:
        a ,b = 0, 1
        for i in range(2, n+1):
            step += 1
            a ,b = b, a+b
        return b , step
    
def fibonacci_recursive(n):
    """
    Time complexity : O(2^n)
    Space complextiy : O(n)
    """
    step = 0
    if n==0:
        step += 1
        return 0 , step
    elif n==1:
        step += 1
        return 1 , step
    else:
        fib1 , step1 = fibonacci_recursive(n-1)
        fib2 , step2 = fibonacci_recursive(n-2)
        step = step1 + step2 + 1
        return fib1 + fib2 , step

if __name__ == "__main__":
    
    n = 8
    fib_iter, steps_iter = fibonacci_iterative(n)
    print(f"Iterative: Fibonacci({n}) = {fib_iter}, Steps = {steps_iter}")
    
    fib_rec, steps_rec = fibonacci_recursive(n)
    print(f"Recursive: Fibonacci({n}) = {fib_rec}, Steps = {steps_rec}")

    