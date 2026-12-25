"""날짜 계산에 쓰는 함수."""


def is_leap_year(year: int) -> bool:
    """윤년이면 True, 아니면 False를 돌려준다.

    4로 나누어떨어지면 윤년이다. 단, 100으로 나누어떨어지는 해는 400으로도
    나누어떨어져야 윤년이다.

    >>> is_leap_year(2024)
    True
    >>> is_leap_year(2026)
    False
    >>> is_leap_year(1900)
    False
    >>> is_leap_year(2000)
    True
    """
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
