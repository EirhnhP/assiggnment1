N = int(input("Δώσε έναν αριθμό: "))

digits = str(N)

min_digit = int(digits[0])
max_digit = int(digits[0])

for d in digits:
    d = int(d)
    
    if d < min_digit:
        min_digit = d
    
    if d > max_digit:
        max_digit = d

print(min_digit, max_digit)