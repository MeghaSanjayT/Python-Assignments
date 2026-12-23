# write a program which accepts the number from user and display its square of that number: 
def DisplaySquare(iNo):
    iSquare = iNo * iNo
    return iSquare

def main():
    iValue = int(input("Enter the Number : ")) 

    iAns = DisplaySquare(iValue)

    print("The Square of the number is : ", iAns)

if __name__ == "__main__":
    main()

