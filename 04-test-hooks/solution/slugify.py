import re


def slugify(value: str) -> str:
    """Turn text into a lowercase URL slug; spell ampersand as 'and'."""
    value = value.lower().replace("&", " and ").strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")
