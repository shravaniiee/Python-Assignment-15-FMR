def main():
    Names=[]

    N=int(input("Enter how many strings: "))

    for i in range(N):
        Str=input("Enter string: ")
        Names.append(Str)

    Result=list(filter(lambda Str: len(Str)>5, Names))

    print("Strings having length greater than 5:", Result)


if __name__=="__main__":
    main()