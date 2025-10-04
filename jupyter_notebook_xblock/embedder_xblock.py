from typing import Any, List, Tuple

import logging
from urllib.parse import urlencode

import pkg_resources
from django.urls import reverse

from xblock.core import XBlock
from xblock.fields import Scope, String, Integer
from xblock.fragment import Fragment
from xblockutils.studio_editable import StudioEditableXBlockMixin

logger = logging.getLogger(__name__)


def _(text: str) -> str:
    """Dummy ugettext."""
    return text


# pylint: disable=too-many-ancestors
class NotebookEmbedderXBlock(XBlock, StudioEditableXBlockMixin):
    """Embed full or a section of Jupyter notebook."""

    display_name = String(
        display_name=_("Display Name"),
        help=_("Display name for this module"),
        default=_("Jupyter Notebook Embedder"),
        scope=Scope.settings,
    )

    notebook_url = String(
        display_name=_("Jupyter Notebook URL"),
        help=_("URL to the .ipynb file"),
        default="https://path/to/file.ipynb",
        scope=Scope.content,
    )

    images_dir_url = String(
        display_name=_("Images Directory URL"),
        help=_("(Optional) URL to the images directory"),
        default="",
        scope=Scope.content,
    )

    start_tag = String(
        display_name="Start Tag",
        help=_(
            "(Optional) Find the first occurrence of this text "
            "and display notebook starting from this cell",
        ),
        default="",
        scope=Scope.content,
    )

    end_tag = String(
        display_name="End Tag",
        help=_(
            "(Optional) Find the first occurrence of this text "
            "and display notebook up to this cell (exclusive)",
        ),
        default="",
        scope=Scope.content,
    )

    height = Integer(
        display_name=_("Display height (px)"),
        help=_("Height of iframe"),
        default=500,
        scope=Scope.content,
    )

    editable_fields = (
        "display_name",
        "notebook_url",
        "images_dir_url",
        "start_tag",
        "end_tag",
        "height",
    )

    @staticmethod
    def resource_string(path: str) -> str:
        """Handy helper for getting resources from our kit."""
        data = pkg_resources.resource_string(__name__, path)
        return data.decode("utf8")

    def student_view(self, _: Any = None) -> Fragment:
        """Return the primary view to show to students when viewing courses."""
        params = urlencode(
            {
                "notebook_url": self.notebook_url,
                "images_dir_url": self.images_dir_url,
                "start_tag": self.start_tag,
                "end_tag": self.end_tag,
            },
        )
        base_url = reverse("jupyter_notebook_xblock:jupyter_notebook_export")
        full_url = f"{base_url}?{params}"
        logger.info("Notebook full_url=%s", full_url)

        template = self.resource_string("static/embedder/html/student_view.html").format(
            self.height,
            full_url,
        )

        frag = Fragment(template)
        return frag

    @staticmethod
    def workbench_scenarios() -> List[Tuple[str, str]]:
        """A canned scenario for display in the workbench."""
        sample_url = (
            "https://raw.githubusercontent.com/"
            "ipython/ipython-in-depth/"
            "7e5ce96cc9251083979efdfc393425f1229a4a68/"
            "examples/Notebook/Notebook%20Basics.ipynb"
        )
        images_dir_url = (
            "https://raw.githubusercontent.com/"
            "ipython/ipython-in-depth/"
            "7e5ce96cc9251083979efdfc393425f1229a4a68/"
            "examples/Notebook/images/"
        )

        return [
            (
                "Embed Jupyter Notebook",
                f"""
                <vertical_demo>
                  <embed_notebook
                    notebook_url=""
                    start_tag=""
                    end_tag=""
                    images_dir_url=""
                  />

                  <embed_notebook
                    notebook_url="{sample_url}"
                    start_tag=""
                    end_tag=""
                    images_dir_url="{images_dir_url}"
                  />
                </vertical_demo>
                """,
            ),
        ]
