def main():
    Numbers=[]

    No=int(input("Enter how many numbers: "))

    for i in range(No):
        No = int(input("Enter number: "))
        Numbers.append(No)

    Square=list(map(lambda No:No*No, Numbers))

    print("Squares:",Square)


if __name__=="__main__":
    main()