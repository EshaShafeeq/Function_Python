
def digit_sum(n):
    if n == 0:              # base case: no digits left
        return 0
    return (n % 10) + digit_sum(n // 10)   # last digit + sum of the rest

print(digit_sum(4567))      # 22



# Think: forgetting the base case
# no base case so n goes negative forever
# bad_countdown(3)
#RecursionError: maximum recursion depth exceeded
# Why? 'cause Python has a limit (usually ~1000 calls) and Without a base case the function calls itself forever until it hits that limit.