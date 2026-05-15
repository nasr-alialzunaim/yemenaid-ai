import json


def to_json_list(values: list[str]) -> str:
    return json.dumps(values, ensure_ascii=False)


def from_json_list(value: str | None) -> list[str]:
    if not value:
        return []
    try:
        data = json.loads(value)
        if isinstance(data, list):
            return [str(item) for item in data]
    except json.JSONDecodeError:
        return []
    return []
