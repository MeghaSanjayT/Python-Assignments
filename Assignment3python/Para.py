

def DisplayAge(iNO): #fuction with parameter
    iAge = 0

    iAge = iNO
    return iAge

def Display(): #fuction without parameter
    print("inside Display")

def main():
    iValue = int(input("Enter the Age : "))

    iRet = DisplayAge(iValue)
    print("User Age is :  ", iRet)

    Display()

if __name__ == "__main__":
    main()