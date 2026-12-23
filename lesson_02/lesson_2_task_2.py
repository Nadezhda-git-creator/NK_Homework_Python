def is_year_leap(year):
    return year % 4 == 0


user_year = int(input("Является ли високосным год: "))
result = is_year_leap(user_year)
print(f"год {user_year}: {result}")
