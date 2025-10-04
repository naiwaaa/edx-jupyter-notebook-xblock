import logging

from django.http import HttpResponse
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.request import Request

from jupyter_notebook_xblock.exporter import notebook_exporter
from jupyter_notebook_xblock.rest.serializers import NotebookSerializer  # type: ignore

logger = logging.getLogger(__name__)


class JupyterNotebookExporterAPI(APIView):
    """Return Jupyter Notebook as a HTML page."""

    # pylint: disable=no-self-use
    def get(self, request: Request) -> HttpResponse:
        """Handle GET request."""
        serializer = NotebookSerializer(data=request.query_params)

        if not serializer.is_valid():
            return HttpResponse(
                str(serializer.errors),
                status=status.HTTP_400_BAD_REQUEST,
            )

        notebook_data = serializer.validated_data
        logger.info(notebook_data)

        notebook_url = notebook_data["notebook_url"]
        try:
            html = notebook_exporter.export(
                notebook_url,
                images_dir_url=notebook_data["images_dir_url"],
                start_tag=notebook_data["start_tag"],
                end_tag=notebook_data["end_tag"],
            )
        except ValueError as ex:
            logger.exception(ex)
            error = (
                f"Failed to show the notebook in {notebook_url}. "
                "Please check your notebook to make sure "
                "it doesn't contain any unsupported component."
            )
            return HttpResponse(error, status=status.HTTP_400_BAD_REQUEST)
        except Exception as ex:  # pylint: disable=broad-except
            logger.exception(ex)
            error = (
                "An unexpected error has occurred. "
                "Please reach out to course staff to report the error."
            )
            return HttpResponse(error, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return HttpResponse(html, status=status.HTTP_200_OK)
