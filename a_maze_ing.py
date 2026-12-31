from sys import argv
from parser.parser import Parser


def main() -> None:
    if len(argv) > 2:
        print("[ERROR] Parsed in too many args!")
        exit(1)
    parse = Parser(argv[1])


if __name__ == "__main__":
    main()
