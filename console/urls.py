from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProjectViewSet, RegisterView, CustomLoginView

# إعداد الـ Router للمشاريع
router = DefaultRouter()
router.register(r'projects', ProjectViewSet, basename='project')

urlpatterns = [
    # Authentication URLs
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),

    # Projects URLs (يتضمن create, list, update, delete, view)
    path('', include(router.urls)),
]