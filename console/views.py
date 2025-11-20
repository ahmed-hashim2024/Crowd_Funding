from django.shortcuts import render



from rest_framework import viewsets, generics, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from .models import Project, User
from .serializers import ProjectSerializer, RegistrationSerializer
from .permissions import IsOwnerOrReadOnly
from django.utils.dateparse import parse_date

# 1. Registration View
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = RegistrationSerializer

# 2. Login View (Custom to return user info + token)
class CustomLoginView(ObtainAuthToken):
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user_id': user.pk,
            'email': user.email
        })

# 3. Projects ViewSet (CRUD + Search)
class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

    def get_queryset(self):
        """
        دالة لإرجاع المشاريع مع إمكانية البحث بالتاريخ
        Bonus: Search for a project using date
        Example URL: /api/projects/?date=2023-10-25
        """
        queryset = Project.objects.all()
        date_param = self.request.query_params.get('date', None)
        
        if date_param:
            # البحث في تاريخ البداية أو النهاية
            queryset = queryset.filter(
                start_time__date=date_param
            ) | queryset.filter(
                end_time__date=date_param
            )
        
        return queryset

    def perform_create(self, serializer):
        # تعيين المستخدم الحالي كصاحب للمشروع عند الإنشاء
        serializer.save(created_by=self.request.user)