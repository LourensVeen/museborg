"""Parses a Python file and extracts museborg interface declarations.

This uses Python's ``ast`` library to parse a python source file, and looks for classes
tagged with the `:py:class:museborg.decorator.interface`_ decorator. It then creates a
description of the classes found an the functions inside of them for use by the code
generator.
"""

import ast
from dataclasses import dataclass
from pathlib import Path


@dataclass
class FunctionDesc:
    """Describe a function in an interface."""

    name: str


@dataclass
class ClassDesc:
    """Describe a class declaring an interface."""

    name: str
    functions: list[FunctionDesc]


def parse_file(input_file: Path) -> list[ClassDesc]:
    """Parse the given file and return a list of interface classes.

    Args:
        input_file: Path to the input file to read.
    """
    with input_file.open("r") as f:
        contents = f.read()

    return _parse_contents(str(input_file), contents)


def _parse_contents(file_name: str, contents: str) -> list[ClassDesc]:
    result = []
    module = ast.parse(contents, file_name, "exec")

    imports = _parse_imports(module)

    for stmt in module.body:
        if isinstance(stmt, ast.ClassDef):
            if not stmt.decorator_list:
                continue

            matched_decorators = [
                imports[n.id] == "museborg.interface"
                for n in stmt.decorator_list
                if isinstance(n, ast.Name)
            ]

            matched_decorators.extend(
                [
                    imports[n.value.id] == "museborg" and n.attr == "interface"
                    for n in stmt.decorator_list
                    if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name)
                ]
            )

            if not any(matched_decorators):
                continue

            functions = []
            for stmt2 in stmt.body:
                if isinstance(stmt2, ast.FunctionDef):
                    fd = FunctionDesc(stmt2.name)
                    functions.append(fd)

            result.append(ClassDesc(stmt.name, functions))

    return result


def _parse_imports(module: ast.Module) -> dict[str, str]:
    """Parse imports and return alias to full name mapping."""
    result = {}
    for stmt in module.body:
        if isinstance(stmt, ast.Import):
            for alias in stmt.names:
                result[alias.asname or alias.name] = alias.name
        elif isinstance(stmt, ast.ImportFrom):
            for alias in stmt.names:
                result[alias.asname or alias.name] = f"{stmt.module}.{alias.name}"

    return result
