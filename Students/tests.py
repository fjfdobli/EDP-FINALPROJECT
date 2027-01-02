from django.db import connection
from django.db.migrations.executor import MigrationExecutor
from django.test import TestCase, TransactionTestCase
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


class GenderMigrationTests(TransactionTestCase):
    def migrate(self, target):
        executor = MigrationExecutor(connection)
        executor.loader.build_graph()
        executor.migrate([("Students", target)])
        return executor.loader.project_state([("Students", target)]).apps

    def tearDown(self):
        self.migrate("0002_alter_student_gender")

    def test_old_single_letter_genders_become_full_names(self):
        old_apps = self.migrate("0001_initial")
        OldStudent = old_apps.get_model("Students", "Student")
        OldStudent.objects.create(firstName="Ana", lastName="Cruz", course="BS-IT", gender="F", age=20)
        OldStudent.objects.create(firstName="Ben", lastName="Reyes", course="BS-CS", gender="M", age=21)

        new_apps = self.migrate("0002_alter_student_gender")
        NewStudent = new_apps.get_model("Students", "Student")
        self.assertEqual(
            sorted(NewStudent.objects.values_list("gender", flat=True)), ["Female", "Male"]
        )

    def test_the_field_fits_the_names_the_form_sends(self):
        field = Student._meta.get_field("gender")
        self.assertGreaterEqual(field.max_length, len("Female"))
        student = Student(firstName="Ana", lastName="Cruz", course="BS-IT", gender="Female", age=20)
        student.full_clean()


class StudentListFilterTests(TestCase):
    def setUp(self):
        Student.objects.create(firstName="Ana", lastName="Cruz", course="BS-IT", gender="Female", age=20)
        Student.objects.create(firstName="Ben", lastName="Reyes", course="BS-CS", gender="Male", age=25)

    def names(self, **params):
        response = self.client.get(reverse("studentList"), params)
        return sorted(str(s) for s in response.context["students"])

    def test_no_filter_lists_everyone(self):
        self.assertEqual(self.names(), ["Ana Cruz", "Ben Reyes"])

    def test_filters_by_name_gender_course_and_age(self):
        self.assertEqual(self.names(name="reyes"), ["Ben Reyes"])
        self.assertEqual(self.names(gender="Female"), ["Ana Cruz"])
        self.assertEqual(self.names(course="BS-CS"), ["Ben Reyes"])
        self.assertEqual(self.names(minAge="21"), ["Ben Reyes"])
        self.assertEqual(self.names(maxAge="21"), ["Ana Cruz"])
