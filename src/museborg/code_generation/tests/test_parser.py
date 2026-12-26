from museborg.code_generation.parser import ClassDesc, _parse_contents


def test_parse_contents() -> None:
    contents = """
from museborg import interface
from museborg import interface as mbif
import museborg
import museborg as mb


@interface
class A:
    def __init__(self) -> None:
        ...

@museborg.interface
class B:
    def __init__(self) -> None:
        ...

    def run_until(self, end_time: float) -> None:
        ...

@mb.interface
class C:
    ...

@mbif
class D:
    ...
    """

    result = _parse_contents("<string>", contents)

    assert len(result) == 4

    assert isinstance(result[0], ClassDesc)
    assert result[0].name == "A"
    assert len(result[0].functions) == 1
    assert result[0].functions[0].name == "__init__"

    assert isinstance(result[1], ClassDesc)
    assert result[1].name == "B"
    assert len(result[1].functions) == 2
    assert result[1].functions[0].name == "__init__"
    assert result[1].functions[1].name == "run_until"
