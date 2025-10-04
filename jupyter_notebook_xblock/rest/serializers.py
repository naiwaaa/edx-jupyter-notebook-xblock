# type: ignore
from rest_framework import serializers


# pylint: disable=abstract-method
class NotebookSerializer(serializers.Serializer):
    """Notebook API representation."""

    notebook_url = serializers.URLField()
    images_dir_url = serializers.URLField(required=False, allow_blank=True)
    start_tag = serializers.CharField(required=False, allow_blank=True)
    end_tag = serializers.CharField(required=False, allow_blank=True)
