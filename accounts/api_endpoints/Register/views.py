from rest_framework.generics import CreateAPIView

from accounts.models import User
from accounts.api_endpoints.Register.serializers import RegisterSerializer


class RegisterAPIView(CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = []
    authentication_classes = []
