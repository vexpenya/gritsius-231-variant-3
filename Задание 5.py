from math import comb
blue = 12
red = 13
total = blue + red
total_ways = comb(total, 2)
favorable_ways = comb(blue, 2) + comb(red, 2)
probability = favorable_ways / total_ways
print(f"Вероятность, что фломастеры одного цвета: {probability:.3f}")
