from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from students.models import Student

class StudentAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="demo", password="StrongPass123!")
    def login(self):
        return self.client.post("/api/auth/login/", {"username":"demo","password":"StrongPass123!"}, format="json")
    def test_registration_and_login(self):
        response = self.client.post("/api/auth/register/", {"username":"newuser","email":"new@example.com","password":"StrongPass123!"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        response = self.login()
        self.assertEqual(response.status_code, status.HTTP_200_OK)
    def test_student_endpoints_require_login(self):
        self.assertEqual(self.client.get("/api/students/").status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(self.client.get("/api/dashboard/").status_code, status.HTTP_403_FORBIDDEN)
    def test_student_crud_and_dashboard(self):
        self.login()
        payload = {"student_id":"STU-001","full_name":"Asha Rao","email":"asha@example.com","department":"Computer Science","year_of_study":2,"phone_number":"9876543210"}
        response = self.client.post("/api/students/", payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        pk = response.data["id"]
        self.assertEqual(self.client.get("/api/students/").status_code, status.HTTP_200_OK)
        payload["phone_number"] = "9876500000"
        self.assertEqual(self.client.put(f"/api/students/{pk}/", payload, format="json").status_code, status.HTTP_200_OK)
        dashboard = self.client.get("/api/dashboard/")
        self.assertEqual(dashboard.data["total_students"], 1)
        self.assertEqual(self.client.delete(f"/api/students/{pk}/").status_code, status.HTTP_204_NO_CONTENT)
