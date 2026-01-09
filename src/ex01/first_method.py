class Research:
    def file_reader(self):
        with open("data.csv", "r") as f:
            return f.read()
        
def main():
    r=Research()
    print(r.file_reader(), end="")

if __name__ == "__main__":
    main()   
