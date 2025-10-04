from typing import Match

import re
import logging
from urllib.parse import urljoin

logger = logging.getLogger(__name__)


class PostProcessorBase:
    """PostProcessor base class."""

    def __call__(self, html: str) -> str:
        """Run postprocess."""
        return self.postprocess(html)

    def postprocess(self, html: str) -> str:
        # pylint: disable=no-self-use
        """Postprocess the html."""
        raise NotImplementedError()


class ImageReplacementPostProcessor(PostProcessorBase):
    # pylint: disable=abstract-method
    """Replace img src attribute with absolute path."""

    def __init__(self, images_dir_url: str):
        PostProcessorBase.__init__(self)
        self.images_dir_url = images_dir_url

    def postprocess(self, html: str) -> str:
        """Postprocess the html."""
        matches = re.findall(r"<img.+src=\"((?!http).+?)\"", html)
        print(matches)

        for match in matches:
            tail = match.split("/")[-1]
            processed_url = urljoin(f"{self.images_dir_url}/", tail)

            html = html.replace(match, processed_url)

        return html


class LinkPostProcessor(PostProcessorBase):
    """A postprocessor to add `target=_blank` attribute to all `<a href=...>` links."""

    # pylint: disable=arguments-differ
    def postprocess(self, html: str) -> str:
        """Postprocess the html."""
        return re.sub("(<a .+?>)", self._add_target, html)

    def _add_target(self, matchobj: Match[str]) -> str:
        # pylint: disable=no-self-use
        match = matchobj.group(0)
        return f"{match[:2]} target='_blank' {match[3:]}"


class BoxShadowRemovalPostProcessor(PostProcessorBase):  # pragma: no cover
    """A postprocessor to remove box shadow around document."""

    # pylint: disable=arguments-differ
    def postprocess(self, html: str) -> str:
        """Postprocess the html."""
        container = "#notebook-container"
        logger.debug("Found #notebook-container class: %d", html.find(container))

        return html.replace(container, "#doesnotexisthere")
