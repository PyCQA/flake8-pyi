import builtins

good1: complex | float | int
good2: complex | float | int | None

bad1: int | float | complex  # Y070 Use "complex | float | int" instead of "int | float | complex"
bad2: float | complex | int  # Y070 Use "complex | float | int" instead of "float | complex | int"

def say_hello(age: int | complex | float) -> None:  # Y070 Use "complex | float | int" instead of "int | complex | float"
    ...

def get_age() -> float | complex | int:  # Y070 Use "complex | float | int" instead of "float | complex | int"
    ...

class OtherT:
    ...

bad3: int | OtherT | float  # Y070 Use "float | int" instead of "int | float"
bad4: int | float | OtherT  # Y070 Use "float | int" instead of "int | float"
good3: float | int | OtherT
more_than_three_types1: int | OtherT | complex | float | bool  # Y070 Use "complex | float | int" instead of "int | complex | float"
# Non-numeric members are ignored
more_than_three_types2: complex | list[str] | float | int | OtherT

more_than_three_types3: complex | list[str] | int | float | OtherT  # Y070 Use "complex | float | int" instead of "complex | int | float"

good4: float | int
good5: builtins.float | builtins.int
bad5: builtins.int | builtins.float  # Y070 Use "float | int" instead of "int | float"
bad6: builtins.int | float | complex  # Y070 Use "complex | float | int" instead of "int | float | complex"
bad7: int | float  # Y070 Use "float | int" instead of "int | float"

good: str | complex | float | int
is_too_good: str | float | int

grouped: int | (str | float)  # Y070 Use "float | int" instead of "int | float"
