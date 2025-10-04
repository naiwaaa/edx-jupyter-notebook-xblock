import pytest

from nbformat import NotebookNode

from jupyter_notebook_xblock.exporter.preprocessors import SubCellPreprocessor


def subcell_preprocessor(start_tag: str, end_tag: str) -> SubCellPreprocessor:
    preprocessor = SubCellPreprocessor()
    preprocessor.enabled = True
    preprocessor.start_tag = start_tag
    preprocessor.end_tag = end_tag
    return preprocessor


@pytest.mark.parametrize(
    ("start_tag", "end_tag", "want"),
    [
        ("", "", 22),
        ("Numpy examples", "", 19),
        ("", "Numpy examples", 3),
        ("Matplotlib examples", "Complex Markdown", 3),
        ("import math", "![charts](./charts.jpg)", 4),
        ("Not found", "Images", 16),
    ],
)
def test_subcell_preprocessor(
    notebook_numpy: NotebookNode,
    start_tag: str,
    end_tag: str,
    want: int,
) -> None:
    preprocessor = subcell_preprocessor(start_tag, end_tag)
    processed, _ = preprocessor(notebook_numpy, None)
    assert len(processed.cells) == want
