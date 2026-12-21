from typing import Any, TypeAlias

import ujson

JsonType: TypeAlias = None | bool | int | float | str | list["JsonType"] | dict[str, "JsonType"]


def fast_loads(str_json: str | bytes | bytearray) -> JsonType:
    return ujson.loads(str_json)


def fast_dumps(obj: JsonType, ensure_ascii: bool = False, **kwargs: Any) -> str:
    return ujson.dumps(obj, ensure_ascii=ensure_ascii, **kwargs)
