#Write code to return the nth Fibonacci number 

def fibonacci(n,memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci(n-1,memo) + fibonacci(n-2,memo)
    return memo[n]
n = int(input("Enter the value of n: "))
print(f"The {n}th Fibonacci number is: {fibonacci(n)}")