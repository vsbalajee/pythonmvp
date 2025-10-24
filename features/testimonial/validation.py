from typing import Dict, Any, List


def validate_testimonial(data: Dict[str, Any]) -> tuple[bool, List[str]]:
    errors = []

    if not data.get("client_name"):
        errors.append("client_name is required")
    if not data.get("quote"):
        errors.append("quote is required")

    return len(errors) == 0, errors


def validate_field(field_name: str, value: Any) -> tuple[bool, str]:
    if not value:
        return False, f"{field_name} cannot be empty"

    return True, ""
