from django.urls import path, include

urlpatterns = [
    path("", include("auth_app.api.urls")),
    path("", include("marketplace_app.api.urls")),
]
