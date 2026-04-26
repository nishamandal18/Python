# Implicit Type Conversion (Automatic): Python converts int → float
# Why does Python convert int to float? ->To avoid loss of data and maintain precision
a = 10
b = 10.3
sum = a+b
print("sum: ", sum)
print(type(sum))

# type casting or explicit type conversion
a1 = str(a)
b1 = int(b)
print(type(a1))
print(type(b1))
