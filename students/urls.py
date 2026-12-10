from django.urls import path
from .views import register, login_view, logout_view, dashboard, StudentListCreateView, StudentDetailView
urlpatterns = [path("auth/register/", register), path("auth/login/", login_view), path("auth/logout/", logout_view), path("dashboard/", dashboard), path("students/", StudentListCreateView.as_view()), path("students/<int:pk>/", StudentDetailView.as_view())]
