def main():
    Numbers=[]

    No=int(input("Enter how many numbers: "))

    for i in range(No):
        No=int(input())
        Numbers.append(No)

    Even=list(filter(lambda No: No%2==0, Numbers))

    Count=len(Even)

    print("Count of even numbers:", Count)


if __name__=="__main__":
    main()