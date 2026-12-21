import re

_ACRONYM_BOUNDARY_RE = re.compile(r"([A-Z]+)([A-Z][a-z])")
_WORD_BOUNDARY_RE = re.compile(r"([a-z0-9])([A-Z])")


def snake2camel(snake: str) -> str:
    """Convert a snake_case string to CamelCase, preserving inner capitalization."""
    return "".join(word[:1].upper() + word[1:] for word in snake.split("_") if word)


def camel2snake(camel: str) -> str:
    """Convert a CamelCase string to snake_case, keeping acronyms as single words."""
    snake = _ACRONYM_BOUNDARY_RE.sub(r"\1_\2", camel)
    return _WORD_BOUNDARY_RE.sub(r"\1_\2", snake).lower()
