def main():
    b = 0
    a = int(input())
    while a!=0:
        if a%3==0 and a%10==4:
            b = a+b
        a = int(input())
    return print(b)

if __name__ == "__main__":
    main()
