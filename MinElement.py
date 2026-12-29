from functools import reduce

def main():
    Numbers=[]

    No=int(input("Enter how many numbers: "))

    for i in range(No):
        No=int(input())
        Numbers.append(No)

    Min = reduce(lambda No1, No2: No1 if No1 < No2 else No2, Numbers)

    print("Minimum number:", Min)


if __name__=="__main__":
    main()