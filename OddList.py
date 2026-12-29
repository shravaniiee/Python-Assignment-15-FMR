def main():
    Numbers=[]

    No=int(input("Enter how many numbers: "))

    for i in range(No):
        No=int(input("Enter number: "))
        Numbers.append(No)

    Odd=list(filter(lambda No: No%2!=0, Numbers))
    print("Odd numbers:", Odd)


if __name__=="__main__":
    main()