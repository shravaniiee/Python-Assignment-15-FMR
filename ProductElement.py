from functools import reduce

def main():
    Numbers=[]

    No=int(input("Enter how many numbers: "))

    for i in range(No):
        No=int(input())
        Numbers.append(No)

    Product=reduce(lambda No1,No2: No1*No2, Numbers)
    print("Product:", Product)


if __name__=="__main__":
    main()