def f(x):
    y = x**2 - 5*x + 6
    return y

x = -100
print("I checked every integer from -100 to 100 and found these solutions:")
while x <= 100:
    if f(x) == 0:
        print(x)
    x += 1
