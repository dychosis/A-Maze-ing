from typing import Any


class Parser:
    def __init__(self, file_name: str) -> None:
        self._config: dict[str, Any] = self._read_config(file_name)

    def _read_config(self, file_name: str) -> dict[str, Any]:
        config: list[str]

        try:
            with open(file_name, "r") as file:
                config = [line.strip() for line in file if not line.startswith('#')]
        except (UnicodeDecodeError, FileNotFoundError, PermissionError) as err:
            print(err)
            exit(1)
        return self._parse_args(config)

    @staticmethod
    def _parse_args(config: list[str]) -> dict[str, Any]:
        dct: dict[str, Any] = {}
        for arg in config:
            print(arg)
        return dct
