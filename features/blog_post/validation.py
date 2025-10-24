from typing import Dict, Any, List


def validate_blog_post(data: Dict[str, Any]) -> tuple[bool, List[str]]:
    errors = []

    if not data.get("title"):
        errors.append("title is required")
    if not data.get("slug"):
        errors.append("slug is required")
    if not data.get("excerpt"):
        errors.append("excerpt is required")
    if not data.get("content"):
        errors.append("content is required")

    return len(errors) == 0, errors


def validate_field(field_name: str, value: Any) -> tuple[bool, str]:
    if not value:
        return False, f"{field_name} cannot be empty"

    return True, ""
