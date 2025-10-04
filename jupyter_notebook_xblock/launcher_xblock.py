from typing import Any, List, Tuple

import logging

import pkg_resources

from xblock.core import XBlock
from xblock.fields import Scope, String
from xblock.fragment import Fragment
from xblockutils.resources import ResourceLoader
from xblockutils.studio_editable import StudioEditableXBlockMixin

from jupyter_notebook_xblock.launcher import get_colab_url

logger = logging.getLogger(__name__)


def _(text: str) -> str:
    """Dummy ugettext."""
    return text


# pylint: disable=too-many-ancestors
class NotebookLauncherXBlock(XBlock, StudioEditableXBlockMixin):
    """Laucn Jupyter notebook."""

    display_name = String(
        display_name=_("Display Name"),
        help=_("Display name for this module"),
        default=_("Jupyter Notebook Launcher"),
        scope=Scope.settings,
    )

    notebook_url = String(
        display_name=_("Jupyter Notebook URL"),
        help=_("URL to the .ipynb file. The hostname must be 'github.com'."),
        default="https://github.com/path/to/file.ipynb",
        scope=Scope.content,
    )

    instructions = String(
        display_name="Instructions",
        help=_("(Optional) Instructions"),
        default="",
        scope=Scope.content,
        multiline_editor="html",
    )

    button_text = String(
        display_name="Button Text",
        help=_("Button Text"),
        default="Open Notebook",
        scope=Scope.content,
    )

    editable_fields = (
        "display_name",
        "notebook_url",
        "instructions",
        "button_text",
    )

    @staticmethod
    def resource_string(path: str) -> str:
        """Handy helper for getting resources from our kit."""
        data = pkg_resources.resource_string(__name__, path)
        return data.decode("utf8")

    def student_view(self, _: Any = None) -> Fragment:
        """Return the primary view to show to students when viewing courses."""
        notebook_url = ""
        error_msg = ""

        try:
            notebook_url = get_colab_url(self.notebook_url)
        except Exception as ex:  # pylint: disable=broad-except
            error_msg = f"Error: {ex}"

        context = {
            "url": notebook_url,
            "error_msg": error_msg,
            "instructions": self.instructions,
            "button_text": self.button_text,
        }

        loader = ResourceLoader("jupyter_notebook_xblock")
        template = loader.render_django_template(
            "static/launcher/html/student_view.html",
            context=context,
        )

        frag = Fragment(template)
        frag.add_css(self.resource_string("static/launcher/css/main.css"))
        return frag

    @staticmethod
    def workbench_scenarios() -> List[Tuple[str, str]]:
        """A canned scenario for display in the workbench."""
        sample_url = (
            "https://github.com/ipython/ipython-in-depth/"
            "blob/7e5ce96cc9/examples/Notebook/Importing%20Notebooks.ipynb"
        )

        return [
            (
                "Launch Jupyter Notebook",
                f"""
                <vertical_demo>
                  <launch_notebook
                    notebook_url=""
                    instructions=""
                    button_text=""
                  />

                  <launch_notebook
                    notebook_url="{sample_url}"
                    instructions="Open Notebook in Google Colab"
                    button_text="Open Notebook in Google Colab"
                  />
                </vertical_demo>
                """,
            ),
        ]
