_SIZE_UNITS = ("B", "KB", "MB", "GB", "TB", "PB")
_DURATION_UNITS = (("s", 60), ("m", 60), ("h", 24))


def get_readable_size(size: float, round_number: int = 2) -> str:
    """
    Usage::
        >>> get_readable_size(0)
        '0B'
        >>> get_readable_size(1000)
        '1000B'
        >>> get_readable_size(1024)
        '1.0KB'
        >>> get_readable_size(2000)
        '1.95KB'
        >>> get_readable_size(-1024)
        '-1.0KB'
        >>> get_readable_size(1024 * 1024)
        '1.0MB'
        >>> get_readable_size(int(1024 * 1024 * 1.94))
        '1.94MB'
        >>> get_readable_size(1024 * 1024 * 1024 * 3)
        '3.0GB'
        >>> get_readable_size(1024 * 1024 * 1024 * 1024 * 4)
        '4.0TB'
        >>> get_readable_size(1024 * 1024 * 1024 * 1024 * 1024 * 5)
        '5.0PB'
        >>> get_readable_size(1024 * 1024 * 1024 * 1024 * 1024 * 1024 * 10)
        '10240.0PB'
    """
    index = 0
    while abs(size) >= 1024 and index < len(_SIZE_UNITS) - 1:
        size /= 1024
        index += 1

    return f"{round(size, round_number)}{_SIZE_UNITS[index]}"


def get_readable_duration(seconds: float, round_number: int = 2) -> str:
    """
    Usage::
        >>> get_readable_duration(0)
        '0s'
        >>> get_readable_duration(1)
        '1s'
        >>> get_readable_duration(-60)
        '-1.0m'
        >>> get_readable_duration(60)
        '1.0m'
        >>> get_readable_duration(3600)
        '1.0h'
        >>> get_readable_duration(86400)
        '1.0d'
    """
    duration = seconds
    for unit, threshold in _DURATION_UNITS:
        if abs(duration) < threshold:
            return f"{round(duration, round_number)}{unit}"
        duration /= threshold

    return f"{round(duration, round_number)}d"
