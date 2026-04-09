# 1
roy = ["Ali", "Vali", "Hasan"]
print(list(map(lambda x: "Mr. " + x, roy)))

# 2
roy = [100, 200, 300]
print(list(map(lambda x: str(x), roy)))

# 3
roy = ["1", "2", "3", "4"]
print(list(map(lambda x: int(x), roy)))

# 4
roy = [5, 10, 15, 20]
print(list(map(lambda x: x / 3, roy)))

# 5
roy = ["hello", "world"]
print(list(map(lambda x: x + "!", roy)))
