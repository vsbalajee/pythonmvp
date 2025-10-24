from typing import Dict, Any, List


def validate_asset_download(data: Dict[str, Any]) -> tuple[bool, List[str]]:
    errors = []

    if not data.get("title"):
        errors.append("title is required")
    if not data.get("asset_type"):
        errors.append("asset_type is required")
    if not data.get("file_url"):
        errors.append("file_url is required")

    return len(errors) == 0, errors


def validate_field(field_name: str, value: Any) -> tuple[bool, str]:
    if not value:
        return False, f"{field_name} cannot be empty"

    return True, ""
