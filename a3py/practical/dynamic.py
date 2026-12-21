import inspect
from importlib import import_module
from types import ModuleType
from typing import Any, TypeVar

T = TypeVar("T")


def find_all_subclasses(module: str | ModuleType, base_class: type[T]) -> list[type[T]]:
    """Find all unique subclasses of base_class accessible in the given module, preserving definition order."""
    if isinstance(module, str):
        module = import_module(module)

    subclasses: dict[type[T], None] = {}
    for obj in vars(module).values():
        if inspect.isclass(obj) and issubclass(obj, base_class) and obj is not base_class:
            subclasses[obj] = None

    return list(subclasses)


def import_string(dotted_path: str) -> Any:
    try:
        module_path, attr_name = dotted_path.rsplit(".", 1)
    except ValueError as err:
        raise ImportError(f"{dotted_path} doesn't look like a module path") from err

    if not module_path or not attr_name:
        raise ImportError(f"{dotted_path} doesn't look like a module path")

    module = import_module(module_path)

    try:
        return getattr(module, attr_name)
    except AttributeError as err:
        raise ImportError(f'Module "{module_path}" does not define a "{attr_name}" attribute/class') from err
