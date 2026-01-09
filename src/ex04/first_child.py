import sys
from random import randint


class Research:
    def __init__(self, path):
        self.path = path

    def file_reader(self):
        with open(self.path, "r") as f:
            lines = f.read().strip().split("\n")

        if lines[0] != "head,tail":
            raise Exception("Invalid header")

        data = []
        for line in lines[1:]:
            if line not in ("0,1", "1,0"):
                raise Exception("Invalid data")
            data.append([int(x) for x in line.split(",")])

        return data


class Calculations:
    def __init__(self, data):
        self.data = data
        self.heads = sum(row[0] for row in data)
        self.tails = sum(row[1] for row in data)

    def fractions(self):
        total = self.heads + self.tails
        return self.heads / total, self.tails / total


class Analytics(Calculations):
    def predict_random(self, n):
        result = []
        for _ in range(n):
            if randint(0, 1) == 0:
                result.append([1, 0])
            else:
                result.append([0, 1])
        return result

    def predict_last(self):
        return self.data[-1]


def main():
    if len(sys.argv) != 2:
        raise Exception("Usage: python3 first_child.py <path>")

    r = Research(sys.argv[1])
    data = r.file_reader()

    analytics = Analytics(data)
    f_heads, f_tails = analytics.fractions()

    print(data)
    print(analytics.heads, analytics.tails)
    print(f_heads, f_tails)
    print(analytics.predict_random(3))
    print(analytics.predict_last())


if __name__ == "__main__":
    main()
