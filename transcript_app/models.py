from django.db import models
from django.utils import timezone

# Student model
class Student(models.Model):
    name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=20, unique=True)
    email = models.EmailField()
    date_of_birth = models.DateField()

    def __str__(self):
        return self.name

# Course model
class Course(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.name

# Transcript model
class Transcript(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)  # Reference Student model
    course = models.ForeignKey(Course, on_delete=models.CASCADE, null=True, blank=True)    # Reference Course model
    grade = models.CharField(max_length=2)
    marks = models.IntegerField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name} - {self.course.name  if self.course else 'No Course'}"
