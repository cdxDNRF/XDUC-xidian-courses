def zhishu_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

def prime_sum(start, end):
    if start > end:
        return 0
    he = (num for num in range(start, end + 1) if zhishu_prime(num))
    return sum(he)

start = 10
end = 50
print(f"在 {start} 到 {end} 范围内，质数的和是：", prime_sum(start, end))