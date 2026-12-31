from pydantic import BaseModel, field_validator, model_validator

from typing import Any, Self


class Parser(BaseModel):
    """Class which contains all of the configuration values"""
    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect: bool

    @field_validator("entry", "exit", mode="before")
    @classmethod
    def verify_positions(cls, value: str) -> tuple[int, int]:
        """Verifies if coordinates are in the (x, y) format"""
        try:
            x, y = value.split(',', 1)
        except ValueError as err:
            raise err
        return int(x), int(y)

    @field_validator("output_file", mode="before")
    @classmethod
    def verify_output_file(cls, value: str) -> str:
        """Removes quotes around the filename if it contains them"""
        if '"' in value:
            return value.strip('"')
        return value

    @model_validator(mode="after")
    def verify_config(self) -> Self:
        """Basic verification of each attribute"""
        if self.width <= 0 or self.height <= 0:
            raise ValueError("Maze dimenstions can't be smaller than 0")
        if any(coord < 0 for coord in self.entry) or any(coord < 0 for coord in self.exit):
            raise ValueError("Coordinates can't be negative")
        if self.entry is self.exit:
            raise ValueError("Entry and Exit coordiantes can't be the same")
        return self

    @classmethod
    def read_config(cls, file_name: str) -> Self:
        """Reads the config file given, turning each key=value pair into a dict"""
        config: dict[str, Any] = {}

        try:
            with open(file_name, "r") as file:
                for line in file:
                    if "=" in line and not line.startswith("#"):
                        key, value = line.strip().split("=", 1)
                        config.update({key.lower(): value})
        except (UnicodeDecodeError, FileNotFoundError, PermissionError) as err:
            raise err
        return cls.model_validate(config)
