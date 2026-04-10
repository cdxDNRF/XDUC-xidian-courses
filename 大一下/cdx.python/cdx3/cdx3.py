for year in range(1950, 2051):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        print(year)