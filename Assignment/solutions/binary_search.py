import re
import time
from pathlib import Path

ROOT_PATH="Assignment/data"

# [[Number of people: ]]
REGEX_VALUE=r"\[\[Number of people: (\d+)\]\]"

months_mapping = {
    "01": "January",
    "02": "February",
    "03": "March",
    "04": "April",
    "05": "May",
    "06": "June",
    "07": "July",
    "08": "August",
    "09": "September",
    "10": "October",
    "11": "November",
    "12": "December",
}

def read_value(year, month):
    path = f"{ROOT_PATH}/{year}/{months_mapping[month]}.txt"

    try:
        with open(path, "r") as f:
            for line in f:
                match = re.search(REGEX_VALUE, line)
                if match:
                    return int(match.group(1))
        return -1
    except Exception as E:
        print(E)
        return None

# Analytics
operation_count = 0
time_per_operation = []

def check_month_exists(year, month):

    print(year, month)
    file_path = Path(f"/Assignment/data/${year}/${month}.txt")
    if file_path.is_file():
        return 1
    else:
        return 0

def find_year(value, min_year=1000, max_year=9333):

    global operation_count
    global time_per_operation

    min = min_year
    max = max_year

    month_keys = list(months_mapping.keys())

    mid = (max + min) // 2

    print(month_keys, type(month_keys))
    print(f"{min} {max} {mid}")

    for idx, _ in enumerate(month_keys):
        while (min <= max):
            start_time = time.perf_counter()
            operation_count += 1

            if not check_month_exists(mid, month_keys[idx]):
                end_time = time.perf_counter()
                time_per_operation.append((end_time-start_time) * 1000)
                break
            month_value = read_value(mid, month_keys[idx])

            if (value == month_value):
                end_time = time.perf_counter()
                time_per_operation.append((end_time-start_time) * 1000)
                return mid
            elif (value > month_value):
                print("Right ", end="")
                min = mid + 1
            elif (value < month_value):
                print("Left ", end="")
                max = mid - 1
            
            mid = (max + min) // 2
            end_time = time.perf_counter()
            time_per_operation.append((end_time-start_time) * 1000)
            print(f"Min: {min}; Max: {max}; Mid: {mid}")
        min = min_year
        max = max_year
        mid = (min + max) // 2
    return -1

if __name__ == "__main__":
    # year = 1000
    # month = "01"
    # value = read_value(year, month)

    # if (value === None):
    #     # do some stuff
    #     pass
    # else:
    #     print(value)

    # 17275     ->  1003 yr
    # 25070108  ->  5166 yr
    # 48595663  ->  9084 yr
    # 50110431  ->  9332 yr

    found_year = find_year(25070108)
    
    print(found_year)
    print("Analytics")
    print(f"Operation Count: {operation_count}")
    print(f"Average Operation time: {sum(time_per_operation)/len(time_per_operation)} ms")
    print(len(time_per_operation))