from django.contrib import admin
from .models import Role, Department, User, Semester, CourseCatalog, CourseOffering, Enrollment, Grade

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ('role_id', 'role_name', 'description')


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('dept_id', 'dept_name', 'office')


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'user_name', 'user_num', 'role', 'dept', 'is_active')
    search_fields = ('user_name', 'user_num', 'email')
    list_filter = ('role', 'dept', 'is_active')


@admin.register(Semester)
class SemesterAdmin(admin.ModelAdmin):
    list_display = ('semester_id', 'year', 'term', 'is_current')


@admin.register(CourseCatalog)
class CourseCatalogAdmin(admin.ModelAdmin):
    list_display = ('course_id', 'course_name', 'credit', 'dept')
    list_filter = ('dept',)


@admin.register(CourseOffering)
class CourseOfferingAdmin(admin.ModelAdmin):
    list_display = ('offering_id', 'course', 'user', 'semester', 'classroom')
    list_filter = ('semester', 'course')


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('enrollment_id', 'user', 'offering', 'status')
    list_filter = ('status',)


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('grade_id', 'enrollment', 'total_score', 'grade_letter', 'GPA')
