import pytest

from jupyter_notebook_xblock.launcher import get_colab_url


@pytest.mark.parametrize(
    ("url", "colab_url"),
    [
        (
            # pylint: disable=line-too-long
            "https://github.com/googlecolab/colabtools/blob/master/notebooks/colab-github-demo.ipynb",  # noqa: E501,B950
            "https://colab.research.google.com/github/googlecolab/colabtools/blob/master/notebooks/colab-github-demo.ipynb",  # noqa: E501,B950
        ),
        (
            # pylint: disable=line-too-long
            "http://github.com/googlecolab/colabtools/blob/master/notebooks/colab-github-demo.ipynb",  # noqa: E501,B950
            "https://colab.research.google.com/github/googlecolab/colabtools/blob/master/notebooks/colab-github-demo.ipynb",  # noqa: E501,B950
        ),
        (
            # pylint: disable=line-too-long
            "http://github.com/googlecolab/colabtools/blob/master/notebooks/colab-github-demo.ipynb/",  # noqa: E501,B950
            "https://colab.research.google.com/github/googlecolab/colabtools/blob/master/notebooks/colab-github-demo.ipynb",  # noqa: E501,B950
        ),
    ],
)
def test_get_colab_url_ok(url: str, colab_url: str) -> None:
    assert get_colab_url(url) == colab_url


@pytest.mark.parametrize(
    ("url"),
    [
        "",
        "https://github.com/",
        "https://raw.githubusercontent.com/random/notebooks/colab-github-demo.ipynb",
    ],
)
def test_get_colab_url_failed(url: str) -> None:
    with pytest.raises(ValueError, match="Invalid notebook URL"):
        get_colab_url(url)
