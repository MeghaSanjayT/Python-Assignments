# Accept number from user and check if it is divisible by 3 and 5

def CheckDivisible(iNo):
    if((iNo % 3 == 0)and(iNo % 5 ==0)):
        return True
    else:
        return False


def main():
    iValue = int(input("Enter the Number : "))

    bFlag = CheckDivisible(iValue)

    if(bFlag == True):
        print("The Number is Divisible by 3 and 5")

    else:
        print("The Number is Not Divisible by 3 and 5")

if __name__ == "__main__":
    main()