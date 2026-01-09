import sys
import os


class Research:
    def __init__(self, path):
        if not os.path.exists(path):
            raise Exception("File does not exist")
        self.path = path

    def file_reader(self, has_header=True):
        with open(self.path, "r") as f:
            lines = f.read().strip().split("\n")

        if has_header:
            if lines[0] != "head,tail":
                raise Exception("Invalid header")
            lines = lines[1:]

        data = []
        for line in lines:
            if line not in ("0,1", "1,0"):
                raise Exception("Invalid data")
            data.append([int(x) for x in line.split(",")])

        return data

    class Calculations:
        def counts(self, data):
            heads = 0
            tails = 0
            for row in data:
                heads += row[0]
                tails += row[1]
            return heads, tails

        def fractions(self, heads, tails):
            total = heads + tails
            return heads / total, tails / total


def main():
    if len(sys.argv) != 2:
        raise Exception("Usage: python3 first_nest.py <path>")

    r = Research(sys.argv[1])
    data = r.file_reader()

    calc = Research.Calculations()
    heads, tails = calc.counts(data)
    f_heads, f_tails = calc.fractions(heads, tails)

    print(data)
    print(heads, tails)
    print(round(f_heads, 4), round(f_tails, 4))


if __name__ == "__main__":
    main()
