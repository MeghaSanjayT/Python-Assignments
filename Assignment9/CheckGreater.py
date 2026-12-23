# Write a program which contain one function chkGreater() that accept 2 and print greater number

def chkGreater(No1, No2):
    if(No1 > No2):
        return True
    else:
        return False


def main():
    iValue1 = int(input("Enter First Number : "))

    iValue2 = int(input("Enter the Second number : "))

    flag = False

    flag = chkGreater(iValue1, iValue2)

    if flag == True:
        print("The Greater number is : ", iValue1)

    else:
        print("The Greater Number is : ", iValue2)

if __name__ == "__main__":
    main() 