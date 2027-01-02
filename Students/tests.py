from django.test import TestCase
from django.urls import reverse

from .models import Student


class PageTemplateTests(TestCase):
    def setUp(self):
        self.student = Student.objects.create(
            firstName="Ana", lastName="Cruz", course="BS-IT", gender="Female", age=20
        )

    def test_list_page_uses_the_students_template(self):
        response = self.client.get(reverse("studentList"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "students/list.html")
        self.assertContains(response, "Ana Cruz")

    def test_add_page_uses_the_students_template(self):
        response = self.client.get(reverse("addStudent"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "students/add.html")

    def test_edit_page_uses_the_students_template(self):
        response = self.client.get(reverse("updateStudent", args=[self.student.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "students/add.html")
