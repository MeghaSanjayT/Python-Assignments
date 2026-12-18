import sys

def Check(iNo):
    print(type(iNo))
    print(id(iNo))
    print(sys.getsizeof(iNo))


def main():
    Value = input("Enter the data : ")

    Check(Value)


if __name__ == "__main__":
    main()