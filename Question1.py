def daysSinceBirthday(birthday):
    """
    Finding how many days since my birthday only taking whole years
    :param birthday: birthday in DD-MM-YYYY format
    :return: Number of days since my birthday
    """
    parts = birthday.split("-")
    birthYear = int(parts[2])

    currentYear = 2026

    wholeYears = currentYear - birthYear - 1
    days = wholeYears * 365

    return days

# we input context into the function to get the answer

birthday = input("Enter your birthday (DD-MM-YYYY): ")

answer = daysSinceBirthday(birthday)
print("Days passed (whole years only):", answer)