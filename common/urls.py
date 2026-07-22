from django.urls import path

from common.api_endpoints import MediaUploadAPIView

urlpatterns = [
    path("media/upload/", MediaUploadAPIView.as_view(), name="media-upload"),
]
