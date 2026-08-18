from typing import List, Dict

class ProtoField:
    def __init__(self, field_type: str, name: str, tag_number: int):
        self.field_type = field_type
        self.name = name
        self.tag_number = tag_number

    def is_snake_case(self) -> bool:
        return self.name.islower() and " " not in self.name and "-" not in self.name
