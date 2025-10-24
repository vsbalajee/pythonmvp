from typing import Dict, Any, List


def validate_team_member(data: Dict[str, Any]) -> tuple[bool, List[str]]:
    errors = []

    if not data.get("name"):
        errors.append("name is required")
    if not data.get("designation"):
        errors.append("designation is required")

    return len(errors) == 0, errors


def validate_field(field_name: str, value: Any) -> tuple[bool, str]:
    if not value:
        return False, f"{field_name} cannot be empty"

    return True, ""
