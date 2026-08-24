from typing import List
from src.core.proto_model import ProtoField

class ProtoLinter:
    @staticmethod
    def lint(fields: List[ProtoField]) -> List[str]:
        violations = []
        tags = set()
        for f in fields:
            if f.tag_number in tags:
                violations.append(f"Tag number collision: tag {f.tag_number} reused by field '{f.name}'")
            tags.add(f.tag_number)
            if not f.is_snake_case():
                violations.append(f"Field name '{f.name}' should be snake_case")
        return violations
