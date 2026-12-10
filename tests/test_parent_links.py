import ast

from flake8_pyi.checker import PyiTreeChecker


def test_nodes_linked_by_other_plugins() -> None:
    # flake8-simplify links every node of the shared tree to its parent and to
    # its siblings. Copying a node for an error message must not follow those
    # links, or a long stub exceeds the recursion limit.
    source = "".join(f"x{i}: int\n" for i in range(1000))
    source += "y: tuple[int]\n"
    source += (
        "class C:\n    def f(self: _T) -> _T: ...\n    def __enter__(self) -> C: ...\n"
    )
    tree = ast.parse(source)
    for parent in ast.walk(tree):
        previous = None
        for child in ast.iter_child_nodes(parent):
            child.parent = parent  # type: ignore[attr-defined]
            child.previous_sibling = previous  # type: ignore[attr-defined]
            if previous is not None:
                previous.next_sibling = child  # type: ignore[attr-defined]
            previous = child

    checker = PyiTreeChecker(tree, source.splitlines(True), "test.pyi")
    codes = {error.message.split()[0] for error in checker.run()}

    assert {"Y019", "Y034", "Y090"} <= codes
