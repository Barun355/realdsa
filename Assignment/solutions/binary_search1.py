import re
from pathlib import Path

ROOT_PATH="./data"

# [[Number of people: ]]
REGEX_VALUE=r"\[\[Number of people: (\d+)\]\]"
START_YEAR=1000
END_YEAR=9333

months_mapping = {
    0: "January",
    1: "February",
    2: "March",
    3: "April",
    4: "May",
    5: "June",
    6: "July",
    7: "August",
    8: "September",
    9: "October",
    10: "November",
    11: "December",
}

def check_month_exists(year, month):
    print(year, month)
    file_path = Path(f"/Assignment/data/${year}/${month}.txt")
    if file_path.is_file():
        return 1
    else:
        return -1

def read_value(year, month):
    path = f"{ROOT_PATH}/{year}/{months_mapping[month]}.txt"

    if (check_month_exists(year, month) == -1):
        return -1
    try:
        with open(path, "r") as f:
            for line in f:
                match = re.search(REGEX_VALUE, line)
                if match:
                    return int(match.group(1))
        return -1
    except Exception as E:
        print(E)
        return -1

def findYearMonth(index):
    return (index // 12) + START_YEAR + 1, index % 12

start_index = 0
end_index = ((END_YEAR - START_YEAR) - 1) * 12 + 3


mid = 0

n1 = 128889
n = 50113385
c = 0

fst_yr, fst_mth = findYearMonth(0)
lst_yr, lst_mth = findYearMonth(end_index)
fst_data = read_value(fst_yr, fst_mth)
lst_data = read_value(lst_yr, lst_mth)

print(start_index, end_index, fst_data, lst_data, lst_yr, lst_mth)

if (n == fst_data):
    print(fst_yr)
    exit()
elif (n == lst_data):
    print(lst_yr)
    exit()
elif (n < fst_data) or (n > lst_data):
    print("Not in the range")
    exit()

while True:
    if (start_index > end_index):
        break;
    mid = (start_index + end_index) // 2

    yr, mth = findYearMonth(mid)

    data = read_value(yr, mth)

    if (data == n):
        print(f"Year found: {yr}, month: {mth}")
        break;
    elif (n < data):
        end_index = mid
    elif (n > data):
        start_index = mid

    c += 1
    print(mid, yr, mth, data, n, c)

    if ( c == 20 ):
        break