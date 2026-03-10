total = float(input("Введите общую сумму счета: "))
people = int(input("Введите количество человек: "))
share = total / people
print(f"Каждый должен заплатить: {share:.2f}")
