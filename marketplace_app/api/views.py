from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response

from marketplace_app.api.serializers import ProfileSerializer
from marketplace_app.models import Profile


class ProfileView(generics.ListCreateAPIView):
    """View for retrieving a user's profile information.

    This view is read-only and returns the profile data associated with
    the authenticated user. The `ProfileSerializer` formats the output
    and includes all relevant fields from the `Profile` model.
    """

    serializer_class = ProfileSerializer
    queryset = Profile.objects.all()
