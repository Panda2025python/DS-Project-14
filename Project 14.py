def get_input():
    n = int(input("Enter number: "))
    if n < 0:
        return
    get_input()

get_input()