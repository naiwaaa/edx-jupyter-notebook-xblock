from pathlib import Path
from unittest.mock import MagicMock

from jupyter_notebook_xblock.exporter import exporter

local_fixtures = Path(__file__).parent / "fixtures"


def test_exporter_empty_args(mocked_fetch_notebook: MagicMock) -> None:
    html = exporter.export(notebook_url="", images_dir_url="", start_tag="", end_tag="")
    want = (local_fixtures / "converted_full_link_postprocessor.html").read_text()

    mocked_fetch_notebook.assert_called_once()
    assert html == want


def test_exporter_all_args(mocked_fetch_notebook: MagicMock) -> None:
    html = exporter.export(
        notebook_url="",
        images_dir_url="http://image/dir",
        start_tag="Images",
        end_tag="",
    )
    want = (local_fixtures / "converted_all_processors.html").read_text()

    mocked_fetch_notebook.assert_called_once()
    assert html == want


def test_fetch_notebook_ok(mock_notebook_request: MagicMock) -> None:
    exporter._fetch_notebook("random_url")  # pylint:disable=protected-access

    mock_notebook_request.assert_called_once_with("random_url")
