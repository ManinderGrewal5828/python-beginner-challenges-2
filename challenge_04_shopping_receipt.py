item1 = input("Enter item 1 name: ")
price1 = float(input("Enter item 1 price: "))

item2 = input("Enter item 2 name: ")
price2 = float(input("Enter item 2 price: "))

item3 = input("Enter item 3 name: ")
price3 = float(input("Enter item 3 price: "))

total = price1 + price2 + price3

print("\n------------------------")
print(f"{item1:<15} ${price1:>6.2f}")
print(f"{item2:<15} ${price2:>6.2f}")
print(f"{item3:<15} ${price3:>6.2f}")
print("---------------------------")
print(f"{'Total':<15} ${total:>6.2f}")