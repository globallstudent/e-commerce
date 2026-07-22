from rest_framework.generics import CreateAPIView
from rest_framework.parsers import MultiPartParser
from rest_framework import permissions

from common.models import MediaFile
from common.api_endpoints.MediaUpload.serializers import MediaFileSerializer


class MediaUploadAPIView(CreateAPIView):
    queryset = MediaFile.objects.all()
    serializer_class = MediaFileSerializer
    parser_classes = [MultiPartParser]
    permission_classes = [permissions.IsAdminUser]
