from parser import Parser, ValidationError

from sys import argv


def main() -> None:
    if len(argv) != 2:
        print("[ERROR] Parsed incorrect number of args!")
        exit(1)
    try:
        parser: Parser = Parser.read_config(argv[1])
    except ValidationError as err:
        print(err.errors()[0]["msg"])
        exit(1)
    print(parser)


if __name__ == "__main__":
    main()
