"""함수 작성 예시. 이 파일을 참고해 자기 이름으로 된 파일을 만든다."""


def clamp(value: float, low: float, high: float) -> float:
    """value를 low 이상 high 이하로 맞춘다.

    >>> clamp(120, 0, 100)
    100
    >>> clamp(50, 0, 100)
    50
    """
    if low > high:
        raise ValueError("low는 high보다 클 수 없습니다")
    return max(low, min(value, high))
