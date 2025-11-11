from django.contrib import admin
from .models import Student, Course, Transcript

# Student admin view
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'student_id', 'email', 'date_of_birth')
    search_fields = ('name', 'student_id', 'email')
    list_filter = ('date_of_birth',)
    ordering = ('name',)

# Course admin view
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')
    search_fields = ('name', 'code')
    ordering = ('name',)

# Transcript admin view
@admin.register(Transcript)
class TranscriptAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'grade', 'marks', 'submitted_at')
    list_filter = ('grade', 'course', 'submitted_at')
    search_fields = ('student__name', 'course__name')
    ordering = ('-submitted_at',)
    readonly_fields = ('submitted_at',)
