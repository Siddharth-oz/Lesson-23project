def is_power_of_eight(n):
    if n <= 0 or (n & (n - 1)) != 0: return False
    
    pos = 0
    while n > 1:
        n >>= 1
        pos += 1
        
    return pos % 3 == 0

a = int(input("enter a number"))

if is_power_of_eight(a):
    print("Number is a power of 8")
else:
    print("Number is not a power of 8")