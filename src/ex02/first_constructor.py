import sys
import os


class Research:
    def __init__(self, path):
        if not os.path.exists(path):
            raise Exception("File does not exist")
        self.path = path

    def file_reader(self):
        with open(self.path, "r") as f:
            lines = f.read().strip().split("\n")

        if lines[0] != "head,tail":
            raise Exception("Invalid header")

        data = lines[1:]
        for line in data:
            if line not in ("0,1", "1,0"):
                raise Exception("Invalid data")

        return "\n".join(lines)


def main():
    if len(sys.argv) != 2:
        raise Exception("Usage: python3 first_constructor.py <path>")

    r = Research(sys.argv[1])
    print(r.file_reader())


if __name__ == "__main__":
    main()
