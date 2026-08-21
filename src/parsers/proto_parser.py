from typing import List
from src.core.proto_model import ProtoField

class ProtoParser:
    @staticmethod
    def parse_fields(proto_text: str) -> List[ProtoField]:
        fields = []
        for line in proto_text.splitlines():
            line = line.strip()
            if "=" in line and line.endswith(";"):
                parts = line[:-1].split("=")
                left = parts[0].strip().split()
                tag = int(parts[1].strip())
                if len(left) >= 2:
                    fields.append(ProtoField(left[0], left[1], tag))
        return fields
