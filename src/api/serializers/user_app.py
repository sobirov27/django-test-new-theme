from rest_framework.serializers import ModelSerializer
from apps.users.models import User



class UserListSerializers(ModelSerializer):

    class Meta:
        model = User
        fields = "__all__"
