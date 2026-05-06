from django.contrib.auth.models import Group, User
from rest_framework import permissions, viewsets

from flamingo.ramsey.serializers import GroupSerializer, UserSerializer

# Create your views here.

# tutorial stuff
class UserViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows users to be viewed or edited
    """
    
    queryset = User.objects.all().order_by("-date_joined")
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]


class GroupViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows groups to be viewed or edited.
    """

    queryset = Group.objects.all().order_by("name")
    serializer_class = GroupSerializer
    permissions_classes = [permissions.IsAuthenticated]

