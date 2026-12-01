good1: complex | float | int
good2: complex | float | int | None

bad1: int | float | complex  # Y070 Enforce order of complex | float | int
bad2: float | complex | int  # Y070 Enforce order of complex | float | int

def say_hello(age: int | complex | float) -> None:  # Y070 Enforce order of complex | float | int
    ...

def get_age() -> float | complex | int:  # Y070 Enforce order of complex | float | int
    ...

class OtherT:
    ...

bad3: int | OtherT | float  # Y070 Enforce order of float | int
bad4: int | float | OtherT  # Y070 Enforce order of float | int
good3: float | int | OtherT
