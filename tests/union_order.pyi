# flags: --extend-ignore=Y037

import builtins
import typing
from typing import Optional, Union

good1: complex | float | int
good2: complex | float | int | None

bad1: int | float | complex  # Y070 Enforce order of "complex | float | int"
bad2: float | complex | int  # Y070 Enforce order of "complex | float | int"

def say_hello(age: int | complex | float) -> None:  # Y070 Enforce order of "complex | float | int"
    ...

def get_age() -> float | complex | int:  # Y070 Enforce order of "complex | float | int"
    ...

class OtherT:
    ...

bad3: int | OtherT | float  # Y070 Enforce order of "float | int"
bad4: int | float | OtherT  # Y070 Enforce order of "float | int"
good3: float | int | OtherT
more_than_three_types1: int | OtherT | complex | float | bool  # Y070 Enforce order of "complex | float | int"
# Non-numeric members are ignored
more_than_three_types2: complex | list[str] | float | int | OtherT
more_than_three_types3: complex | list[str] | int | float | OtherT  # Y070 Enforce order of "complex | float | int"

good4: float | int
good5: builtins.float | builtins.int
bad5: builtins.int | builtins.float  # Y070 Enforce order of "float | int"
bad6: builtins.int | float | complex  # Y070 Enforce order of "complex | float | int"
bad7: int | float  # Y070 Enforce order of "float | int"

good: str | complex | float | int
is_too_good: str | float | int

# Subscripted `Union`s are checked too
good6: Union[complex, float, int]
bad8: Union[int, float]  # Y070 Enforce order of float | int
bad9: typing.Union[int, str, float, complex]  # Y070 Enforce order of complex | float | int
bad10: Optional[Union[float, complex]]  # Y070 Enforce order of complex | float
