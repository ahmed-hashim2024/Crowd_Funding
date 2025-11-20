from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProjectViewSet, RegisterView, CustomLoginView

# Setting up the router for projects
router = DefaultRouter()
router.register(r'projects', ProjectViewSet, basename='project')

urlpatterns = [
    # Authentication URLs
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),

    # Projects URLs (including create, list, update, delete, view)
    path('', include(router.urls)),
]