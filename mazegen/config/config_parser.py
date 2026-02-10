#!/usr/bin/env python3
from mazegen.config.exceptions import ConfigError
from mazegen.config.models import Config
from typing import Dict, Any


class ConfigParser:
    """
    Docstring for ConfigParser
    """
    def __init__(self, path: str) -> None:
        self.path: str = path
        self.values: Dict[str, Any] = {}

    def parse(self) -> None:
        VALID_ALGORITHMS = {"DFS", "PRIM", "RECURSIVE_BACKTRACKER"}
        VALID_DISPLAY_MODES = {"MLX"}
        VALID_KEYS = {
            "WIDTH",
            "HEIGHT",
            "ENTRY",
            "EXIT",
            "OUTPUT_FILE",
            "PERFECT",
            "SEED",
            "ALGORITHM",
            "DISPLAY_MODE",
        }

        with open(self.path, "r", encoding="utf-8") as f:
            for index, raw in enumerate(f, start=1):
                line = raw.strip()
                line = line.split("#", 1)[0].strip()
                if not line or line.startswith("#"):
                    continue
                if "=" not in line:
                    raise ConfigError(f"Line {index}: invalid format")
                key, value = map(str.strip, line.split("=", 1))
                if not key:
                    raise ConfigError(f"Line {index}: empty key")
                if key.upper() not in VALID_KEYS:
                    raise ConfigError(f"Line {index}: unknown key '{key}'")
                if key.upper() in self.values:
                    raise ConfigError(f"Line {index}: duplicate key '{key}'")

                if key.upper() == "WIDTH" or key.upper() == "HEIGHT":
                    try:
                        int_value = int(value)
                        if int_value <= 0:
                            raise ValueError
                    except ValueError:
                        raise ConfigError(f"Line {index}: '{key}'",
                                          "must be a positive integer")
                    self.values[key.upper()] = int_value
                elif key.upper() == "ENTRY" or key.upper() == "EXIT":
                    try:
                        x_str, y_str = map(str.strip, value.split(","))
                        x, y = int(x_str), int(y_str)
                        if x < 0 or y < 0:
                            raise ValueError
                    except ValueError:
                        raise ConfigError(f"Line {index}:",
                                          f"'{key}' must be in format",
                                          "'x,y' with non-negative integers")
                    self.values[key.upper()] = (y, x)
                elif key.upper() == "OUTPUT_FILE":
                    if not value:
                        raise ConfigError(f"Line {index}:",
                                          "'OUTPUT_FILE' cannot be empty")
                    self.values[key.upper()] = value
                elif key.upper() == "PERFECT":
                    if value.lower() not in {"true", "false"}:
                        raise ConfigError(f"Line {index}: 'PERFECT' must",
                                          "be 'true' or 'false'")
                    self.values[key.upper()] = value.lower() == "true"
                elif key.upper() == "SEED":
                    try:
                        int_value = int(value)
                    except ValueError:
                        raise ConfigError(f"Line {index}:",
                                          "'SEED' must be an integer")
                    self.values[key.upper()] = int_value
                elif key.upper() == "ALGORITHM":
                    if value.upper() not in VALID_ALGORITHMS:
                        raise ConfigError(f"Line {index}:",
                                          f"invalid algorithm '{value}'")
                    self.values[key.upper()] = value.upper()
                elif key.upper() == "DISPLAY_MODE":
                    if value.upper() not in VALID_DISPLAY_MODES:
                        raise ConfigError(f"Line {index}:",
                                          f"invalid display mode '{value}'")
                    self.values[key.upper()] = value.upper()

    def validate(self) -> None:
        def validate_position(x: int, size: int) -> bool:
            return (x == 0) or (x == size - 1)

        required_keys = {"WIDTH", "HEIGHT", "ENTRY", "EXIT",
                         "OUTPUT_FILE", "PERFECT"}
        missing_keys = required_keys - self.values.keys()

        if missing_keys:
            raise ConfigError("Missing required keys:",
                              f"{', '.join(missing_keys)}")

        if self.values["ENTRY"] == self.values["EXIT"]:
            raise ConfigError("ENTRY and EXIT must be different")

        x_entry: int = self.values["ENTRY"][0]
        y_entry: int = self.values["ENTRY"][1]
        x_exit: int = self.values["EXIT"][0]
        y_exit: int = self.values["EXIT"][1]

        if not (validate_position(x_entry, self.values["WIDTH"])
                or validate_position(y_entry, self.values["HEIGHT"])):
            raise ConfigError("ENTRY coordinates must be on the maze border")

        if not (validate_position(x_exit, self.values["WIDTH"])
                or validate_position(y_exit, self.values["HEIGHT"])):
            raise ConfigError("EXIT coordinates must be on the maze border")

        if not (0 <= x_entry < self.values["WIDTH"]
                and 0 <= y_entry < self.values["HEIGHT"]):
            raise ConfigError("ENTRY coordinates out of bounds")

        if not (0 <= x_exit < self.values["WIDTH"]
                and 0 <= y_exit < self.values["HEIGHT"]):
            raise ConfigError("EXIT coordinates out of bounds")

        if "WIDTH" in self.values and "HEIGHT" in self.values:
            if self.values["WIDTH"] < 5 or self.values["HEIGHT"] < 5:
                raise ConfigError("'WIDTH' and 'HEIGHT' must be at least 5")
            if self.values["WIDTH"] > 100 or self.values["HEIGHT"] > 100:
                raise ConfigError("'WIDTH' and 'HEIGHT' must not exceed 100")

        output_file = self.values.get("OUTPUT_FILE", "")

        if not output_file.endswith(".txt"):
            raise ConfigError("OUTPUT_FILE must end with '.txt'")

    def get_values(self) -> Config:
        algorithm = self.values.get("ALGORITHM", "recursive_backtracker")
        if algorithm:
            algorithm = algorithm.lower()
        return Config(
            width=self.values["WIDTH"],
            height=self.values["HEIGHT"],
            entry=self.values["ENTRY"],
            exit=self.values["EXIT"],
            output_file=self.values["OUTPUT_FILE"],
            perfect=self.values["PERFECT"],
            seed=self.values.get("SEED"),
            algorithm=algorithm,
            display_mode=self.values.get("DISPLAY_MODE"),
        )
