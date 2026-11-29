
numbers = [10, 20, 30, 40, 50]

search = int(input("Enter a number: "))

for num in numbers:
    if num == search:
        print("Number found")
        break
else:
    print("Number not found")