N = int(input("Δώσε έναν 4-ψήφιο αριθμό: "))

first = N // 1000
last = N % 10
middle = (N // 10) % 100

new_number = last * 1000 + middle * 10 + first

print(new_number)