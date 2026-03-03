def days_passed(birthday):
    # Birthday format: DD-MM-YYYY
    birth_year = int(birthday.split("-")[2])
    current_year = 2026
    
    total_days = 0
    # Loop through whole years between birth year and current year
    for year in range(birth_year + 1, current_year):
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            total_days += 366
        else:
            total_days += 365

    return total_days
print(days_passed("24-09-2006"))