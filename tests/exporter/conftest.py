from pathlib import Path
from unittest.mock import MagicMock

import pytest
from pytest_mock import MockerFixture

import nbformat
import requests
from nbformat import NotebookNode

from jupyter_notebook_xblock.exporter import exporter


@pytest.fixture()
def notebook_numpy() -> NotebookNode:
    file = Path(__file__).parent / "fixtures" / "notebook.ipynb"
    return nbformat.read(file, as_version=4)


@pytest.fixture()
def mock_notebook_request(mocker: MockerFixture) -> MagicMock:
    file = Path(__file__).parent / "fixtures" / "notebook.ipynb"
    raw = file.read_text()

    mocked = mocker.patch.object(requests, "get")
    mocked.return_value.text = raw
    mocked.return_value.status_code = 200

    return mocked


@pytest.fixture()
def mocked_fetch_notebook(
    mocker: MockerFixture,
    notebook_numpy: NotebookNode,  # pylint: disable=redefined-outer-name
) -> MagicMock:
    mocked = mocker.patch.object(
        exporter,
        "_fetch_notebook",
        return_value=notebook_numpy,
    )
    return mocked
