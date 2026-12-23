# write a program which accepts the number from user and display its cube of that number: 
def DisplayCube(iNo):
    iCube = iNo * iNo * iNo
    return iCube

def main():
    iValue = int(input("Enter the Number : ")) 

    iAns = DisplayCube(iValue)

    print("The Cube of the number is : ", iAns)

if __name__ == "__main__":
    main()
