"""Butun sonni ikkilik va o‘n oltilik sanoq tizimlariga o‘giradi."""


def convert(number):
    return format(number, "b"), format(number, "X")


if __name__ == "__main__":
    try:
        number = int(input("Butun son kiriting: "))
    except ValueError:
        print("Faqat butun son kiriting. Masalan, 42.")
    else:
        binary, hexadecimal = convert(number)
        print("Ikkilik:", binary)
        print("O‘n oltilik:", hexadecimal)
