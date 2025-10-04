import pytest

from jupyter_notebook_xblock.exporter.postprocessors import (
    LinkPostProcessor,
    ImageReplacementPostProcessor,
)


@pytest.mark.parametrize(
    ("html", "want"),
    [
        (
            '<img src="./charts.jpg" alt="charts">',
            '<img src="http://image/dir/charts.jpg" alt="charts">',
        ),
        (
            '<img alt="charts" src="./charts.jpg">',
            '<img alt="charts" src="http://image/dir/charts.jpg">',
        ),
        (
            '<img alt="charts" src="../figures/charts.jpg">',
            '<img alt="charts" src="http://image/dir/charts.jpg">',
        ),
        (
            '<img src="http://placekitten.com/200/300" alt="cat">',
            '<img src="http://placekitten.com/200/300" alt="cat">',
        ),
    ],
)
def test_image_replacement_postprocessor(html: str, want: str) -> None:
    postprocessor = ImageReplacementPostProcessor("http://image/dir")
    assert postprocessor(html) == want


@pytest.mark.parametrize(
    ("html", "want"),
    [
        ("", ""),
        ("<a/>", "<a/>"),
        ("<a />", "<a target='_blank' />"),
        ("<a href=''/>", "<a target='_blank' href=''/>"),
        ("<a href=''></a>", "<a target='_blank' href=''></a>"),
        ("<a href='' rel=''/>", "<a target='_blank' href='' rel=''/>"),
    ],
)
def test_link_postprocessor(html: str, want: str) -> None:
    postprocessor = LinkPostProcessor()
    assert postprocessor.postprocess(html) == want
