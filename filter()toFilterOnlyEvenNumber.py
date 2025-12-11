def find_even_numbers(list_items):
    even_numbers = list(filter(lambda x: x % 2 == 0, list_items))
    print("The EVEN numbers in the list are:")
    for num in even_numbers:
        print(num)

def main():
    list1 = [2, 3, 6, 8, 48, 97, 56]
    find_even_numbers(list1)

if __name__ == "__main__":
    main()
