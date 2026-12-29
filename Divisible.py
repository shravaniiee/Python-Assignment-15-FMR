def main():
    Numbers=[]

    N=int(input("Enter how many numbers: "))

    for i in range(N):
        No=int(input())
        Numbers.append(No)

    Result=list(filter(lambda No: No%3==0 and No%5==0, Numbers))

    print("Numbers divisible by 3 and 5:", Result)


if __name__=="__main__":
    main()