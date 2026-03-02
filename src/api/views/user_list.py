from rest_framework.viewsets import ModelViewSet
from apps.users.models import User
from rest_framework.permissions import AllowAny
from api.serializers.user_app import UserListSerializers
from api.paginations import MyCustomPaginator


class UserModelViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserListSerializers
    permission_classes = [AllowAny]
    pagination_class = MyCustomPaginator
