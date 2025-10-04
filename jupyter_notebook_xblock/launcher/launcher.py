from urllib.parse import urljoin, urlparse


def get_colab_url(notebook_url: str) -> str:
    """Get Google Colab URL."""
    parsed = urlparse(notebook_url)
    parsed_path = parsed.path.strip("/")

    if parsed.netloc != "github.com" or not parsed_path.endswith(".ipynb"):
        raise ValueError(
            "Invalid notebook URL: "
            "The URL must point to a .ipynb file and "
            "hostname must be 'github.com'.",
        )

    colab_url = urljoin("https://colab.research.google.com/github/", parsed_path)

    return colab_url
