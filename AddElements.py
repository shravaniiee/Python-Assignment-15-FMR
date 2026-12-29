from functools import reduce

def main():
    Numbers=[]

    No=int(input("Enter how many numbers: "))

    for i in range(No):
        No=int(input())
        Numbers.append(No)

    Sum = reduce(lambda No1,No2: No1+No2, Numbers)
    print("Addition:", Sum)


if __name__=="__main__":
    main()