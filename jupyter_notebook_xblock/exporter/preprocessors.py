from typing import Any, List, Tuple

import logging

from nbformat import NotebookNode
from traitlets import Unicode
from nbconvert.preprocessors import Preprocessor

logger = logging.getLogger(__name__)


class SubCellPreprocessor(Preprocessor):
    # pylint: disable=abstract-method
    """A preprocessor to extract some cells from a notebook."""

    start_tag = Unicode("", help="").tag(config=True)
    end_tag = Unicode("", help="").tag(config=True)

    def preprocess(
        self,
        nb: NotebookNode,
        resources: Any,
    ) -> Tuple[NotebookNode, Any]:
        """Preprocess the notebook."""
        cells = nb.cells

        start_idx = self._find_idx(cells, self.start_tag, 0)
        end_idx = self._find_idx(cells, self.end_tag, len(cells))

        nb.cells = cells[start_idx:end_idx]
        return nb, resources

    def _find_idx(self, cells: List[Any], text: str, default: int) -> int:
        # pylint: disable=no-self-use
        if text:
            for (idx, cell) in enumerate(cells):
                if text in cell.source:
                    return idx
        return default


class CustomCssRemovalPreprocessor(Preprocessor):  # pragma: no cover
    # pylint: disable=abstract-method
    """A processor to remove the cell that contains custom CSS."""

    def process_cell(self, cell: Any, resources: Any, _: int) -> Tuple[Any, Any]:
        # pylint: disable=no-self-use
        """Preprocess a cell in the notebook."""
        search_text = "from IPython.core.display import HTML"

        if search_text in cell.source:
            cell.source = (
                "Failed to show this cell. "
                "Please check to make sure it doesn't contain any unsupported component."
            )

        return cell, resources
