from dataclasses import dataclass

# @dataclass generates an __init__ (constructor) from the class's annotated fields,


@dataclass
class Checklist:
    header: str
    entries: list[str]


@dataclass
class Customer:
    id: str
    balance: float
    discount: int


@dataclass
class Cable:
    model: str
    length: float
    max_speed: int
    bidirectional: bool


# Plain classes with a hand-written __init__ constructor

# class Checklist:
#     def __init__(self, header: str, entries: list[str]) -> None:
#         self.header = header
#         self.entries = entries


# class Customer:
#     def __init__(self, id: str, balance: float, discount: int) -> None:
#         self.id = id
#         self.balance = balance
#         self.discount = discount


# class Cable:
#     def __init__(self, model: str, length: float, max_speed: int, bidirectional: bool) -> None:
#         self.model = model
#         self.length = length
#         self.max_speed = max_speed
#         self.bidirectional = bidirectional
