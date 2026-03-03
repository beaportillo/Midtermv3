def days_since_birthday("24-09-2006"):
    """
    :param birthday: string in format "DD-MM-YYYY"
    :return: number of days passed (only full years)
    """

    parts = birthday.split("-")

    day = int(parts[0])
    month = int(parts[1])
    year = int(parts[2])

    current_year = 2026   # change if needed

    total_days = 0

    for y in range(year + 1, current_year):

        # check leap year
        if (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0):
            total_days += 366
        else:
            total_days += 365

    return total_days