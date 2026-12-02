INPUT_PATH = 'input.txt'
INPUT_STR = "roygbv"

def read_input(input_path=INPUT_PATH):
    with open(input_path, 'r') as file:
        return file.read()

def build_dist_dict(pattern=INPUT_STR):
    dist_dict = {}
    for i, char1 in enumerate(pattern):
        for j, char2 in enumerate(pattern):
            dist_dict[char1+char2] = (j - i -1) % 6 + 1
    return dist_dict

def find_dist(instructions_str, dist_dict):
    total_dist = 0
    instructions_str = "r" + instructions_str
    for i in range(len(instructions_str)-1):
        total_dist += dist_dict[instructions_str[i:i+2]]
    return total_dist

def make_harder(input_str, pattern=INPUT_STR):
    alphabet = pattern[0] + pattern[::-1][:-1]
    order = {char: index for index, char in enumerate(alphabet)}
    sorted_text = "".join(sorted(input_str, key=lambda char: order[char]))
    return sorted_text

def main():
    input_data = read_input()
    print(input_data)
    dist_dict = build_dist_dict()
    print(f"the total distance:{find_dist(input_data, dist_dict)}")
    hardest_route = make_harder(input_data)
    print(hardest_route)
    print(f"the longest possible distance:{find_dist(hardest_route, dist_dict)}")

if __name__ == "__main__":
    main()
