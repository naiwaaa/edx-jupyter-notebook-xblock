from typing import Any, List

import logging

import nbformat
import requests
from nbformat import NotebookNode
from nbconvert import HTMLExporter
from traitlets.config import Config

from jupyter_notebook_xblock.exporter.preprocessors import SubCellPreprocessor
from jupyter_notebook_xblock.exporter.postprocessors import (
    LinkPostProcessor,
    PostProcessorBase,
    ImageReplacementPostProcessor,
)

logger = logging.getLogger(__name__)


def export(
    notebook_url: str,
    images_dir_url: str = "",
    start_tag: str = "",
    end_tag: str = "",
) -> Any:
    """Export notebook to a HTML page."""
    logger.info("Fetching URL: %s", notebook_url)
    notebook = _fetch_notebook(notebook_url)

    html_exporter = HTMLExporter(config=_build_config(start_tag, end_tag))
    html_exporter.template_name = "classic"
    html, _ = html_exporter.from_notebook_node(notebook)

    html = _postprocess(html, images_dir_url)

    return html


def _fetch_notebook(notebook_url: str) -> NotebookNode:
    """Fetch the notbook from URL and return it as a NotebookNode."""
    response = requests.get(notebook_url)

    response.raise_for_status()

    raw = response.text
    notebook = nbformat.reads(raw, as_version=4)
    return notebook


def _build_config(start_tag: str, end_tag: str) -> Config:
    preprocessors = []
    config = Config()

    if start_tag or end_tag:
        preprocessors.append(SubCellPreprocessor)
        config.SubCellPreprocessor.start_tag = start_tag
        config.SubCellPreprocessor.end_tag = end_tag

    config.HTMLExporter.preprocessors = preprocessors

    return config


def _postprocess(html: str, images_dir_url: str) -> str:
    """Postprocesses raw html."""
    postprocessors: List[PostProcessorBase] = [
        LinkPostProcessor(),
    ]

    if images_dir_url:
        postprocessors.append(ImageReplacementPostProcessor(images_dir_url))

    result = html[:]
    for postprocessor in postprocessors:
        result = postprocessor(html=result)

    return result
