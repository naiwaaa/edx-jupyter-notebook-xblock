"""API to return Jupyter notebook as a HTML page to be used in iframe."""
from django.conf.urls import url

from jupyter_notebook_xblock.rest.views import (  # type: ignore
    JupyterNotebookExporterAPI,
)

# pylint: disable=invalid-name
app_name = "jupyter_notebook_xblock"

urlpatterns = [
    url(
        regex=r"^export/$",
        view=JupyterNotebookExporterAPI.as_view(),
        name="jupyter_notebook_export",
    ),
]
