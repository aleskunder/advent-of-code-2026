INPUT_PATH = 'input.txt'


def read_input(input_path=INPUT_PATH):
    with open(input_path, 'r') as file:
        return [int(line.strip()) for line in file.readlines()]

def find_n_most(items_list:list, n=3, common=True):
    freq_prod = 1
    freq_dict = {i:items_list.count(i) for i in set(items_list)}
    res = sorted(freq_dict.items(), key = lambda x: x[1], reverse = common)[:n]
    while len(res):
        freq_prod *= res.pop()[0]
    print(freq_prod)



def main():
    input_data = read_input()
    find_n_most(input_data)
    find_n_most(input_data, common=False)


if __name__ == "__main__":
    main()
