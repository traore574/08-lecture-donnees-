import csv

def read_data(filename):

    data = []
    with open(filename, newline='') as f:
        reader = csv.reader(f)
        for row in reader:
            data.append([int(x) for x in row])
    return data


def get_list_k(data, k):
    return data[k]


def get_first(lst):
    return lst[0]


def get_last(lst):
    return lst[-1]


def get_max(lst):
    return max(lst)


def get_min(lst):
    return min(lst)


def get_sum(lst):
    return sum(lst)


def main():
    filename = "listes.csv"
    data = read_d: Any           


if __name__ == "__main__":
    main()
