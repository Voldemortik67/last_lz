import pyramid
import Archimed

def main():
    choice = input("Выберите задание (1 - пирамида, 2 - закон Архимеда): ")

    if choice == "1":
        pyramid.start_pyramid()
    elif choice == "2":
        Archimed.start_archimed()
    else:
        print("Неверный выбор")

if __name__ == "__main__":
    main()