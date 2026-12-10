from django.contrib.auth import login, logout
from django.db.models import Count
from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Student
from .serializers import RegistrationSerializer, LoginSerializer, StudentSerializer

@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def register(request):
    serializer = RegistrationSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response({"message":"Account created successfully. You can now log in."}, status=status.HTTP_201_CREATED)

@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def login_view(request):
    serializer = LoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    login(request, serializer.validated_data["user"])
    return Response({"message":"Logged in successfully.","username":request.user.username})

@api_view(["POST"])
def logout_view(request):
    logout(request)
    return Response({"message":"Logged out successfully."})

class StudentListCreateView(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

@api_view(["GET"])
def dashboard(request):
    departments = Student.objects.values("department").annotate(count=Count("id")).order_by("department")
    return Response({"total_students":Student.objects.count(),"departments":list(departments)})
