kwh = float (input("ENter consumption"))
price = 0.0
if kwh > 30:
    price += (kwh-30) * 0.18
    kwh = 30

if kwh > 20:
    price += (kwh-20) * 0.17
    kwh = 20

if kwh > 10:
    price += (kwh-10) * 0.15
    kwh = 10

price += kwh * 0.11

print(f"Total cost: {price:.2f}")

