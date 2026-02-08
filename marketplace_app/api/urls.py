from django.urls import include, path

from marketplace_app.api.views import ProfileView

urlpatterns = [
    path("profiles/", ProfileView.as_view(), name="profile"),
]
