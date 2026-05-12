import statistics

def list_to_matrix(lst):
    while len(lst) < 9:
        lst.append(None)

    matrix = []
    for i in range(0, 9, 3):
        matrix.append(lst[i:i+3])

    return matrix


def list_to_stats(lst):
    clean_list = [x for x in lst if x is not None]

    tpl = tuple(clean_list)

    if len(clean_list) == 0:
        return tpl, None, None, None

    mean_val = statistics.mean(clean_list)
    median_val = statistics.median(clean_list)

    try:
        mode_val = statistics.mode(clean_list)
    except statistics.StatisticsError:
        mode_val = "No unique mode"

    return tpl, mean_val, median_val, mode_val


def process_data(lst):
    matrix = list_to_matrix(lst.copy())
    tpl, mean_val, median_val, mode_val = list_to_stats(lst)

    result = {
        "matrix": matrix,
        "tuple": tpl,
        "mean": mean_val,
        "median": median_val,
        "mode": mode_val
    }

    return result


user_input = input("Enter numbers separated by space: ")
user_list = list(map(int, user_input.split()))

output = process_data(user_list)

for key, value in output.items():
    print(f"{key}: {value}")