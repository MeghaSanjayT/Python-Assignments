# write a function that accepts two numbers and return their multiplication  
def Multiplication(iNo1, iNo2):
    mult = 0

    mult = iNo1 * iNo2
    return mult


def main():
    iValue1 = int(input("Enter the First Number : "))
    iValue2 = int(input("Enter the First Number : "))

    Ans = Multiplication(iValue1,iValue2)
    print("Multiplication : ",Ans)


if __name__ == "__main__":
    main()


