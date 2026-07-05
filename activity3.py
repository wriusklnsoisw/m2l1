units = int(input('enter units consumed'))

if units < 50:
    notaxbill = units * 2.6
    bill = notaxbill + 25
elif units in range(50,101):
    notaxbill = units * 3.25
    bill = notaxbill + 35
elif units in range(100,201):
    notaxbill = units * 5.26
    bill = notaxbill + 45
else:
    notaxbill = units * 8.45
    bill = notaxbill + 75

print(f'your bill is {bill}')

