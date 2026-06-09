from django.db import models

class Role(models.Model):
    role_id = models.BigAutoField(primary_key=True)
    role_name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'ROLES'

    def __str__(self):
        return self.role_name


class Department(models.Model):
    dept_id = models.BigAutoField(primary_key=True)
    dept_name = models.CharField(max_length=100)
    office = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        db_table = 'DEPARTMENTS'

    def __str__(self):
        return self.dept_name


class User(models.Model):
    user_id = models.BigAutoField(primary_key=True)
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True, related_name='users')
    user_name = models.CharField(max_length=100)
    user_num = models.CharField(max_length=50, unique=True)
    dept = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True, related_name='users')
    user_phone = models.CharField(max_length=20, blank=True, null=True)
    status = models.CharField(max_length=50, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    password = models.CharField(max_length=255)
    email = models.EmailField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)
    start_date = models.DateField(blank=True, null=True)
    office = models.CharField(max_length=100, blank=True, null=True)
    grade_year = models.CharField(max_length=50, blank=True, null=True)
    class_name = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        db_table = 'USERS'

    def __str__(self):
        return f"{self.user_name} ({self.user_num})"


class Semester(models.Model):
    semester_id = models.BigAutoField(primary_key=True)
    year = models.IntegerField()
    term = models.CharField(max_length=50)
    start_date = models.DateField()
    end_date = models.DateField()
    is_current = models.BooleanField(default=False)

    class Meta:
        db_table = 'SEMESTERS'

    def __str__(self):
        return f"{self.year} {self.term}"


class CourseCatalog(models.Model):
    course_id = models.BigAutoField(primary_key=True)
    course_name = models.CharField(max_length=200)
    credit = models.DecimalField(max_digits=4, decimal_places=1)
    dept = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, related_name='courses')
    description = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'COURSE_CATALOG'

    def __str__(self):
        return self.course_name


class CourseOffering(models.Model):
    offering_id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='course_offerings')  # Instructor
    course = models.ForeignKey(CourseCatalog, on_delete=models.CASCADE, related_name='offerings')
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE, related_name='offerings')
    max_students = models.IntegerField()
    classroom = models.CharField(max_length=100)
    schedule_time = models.CharField(max_length=100)
    status = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        db_table = 'COURSE_OFFERINGS'

    def __str__(self):
        return f"{self.course.course_name} - {self.semester}"


class Enrollment(models.Model):
    enrollment_id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enrollments')  # Student
    offering = models.ForeignKey(CourseOffering, on_delete=models.CASCADE, related_name='enrollments')
    enroll_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50)

    class Meta:
        db_table = 'ENROLLMENTS'

    def __str__(self):
        return f"{self.user.user_name} -> {self.offering.course.course_name}"


class Grade(models.Model):
    grade_id = models.BigAutoField(primary_key=True)
    enrollment = models.OneToOneField(Enrollment, on_delete=models.CASCADE, related_name='grade')
    midterm_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    final_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    usual_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    total_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    grade_letter = models.CharField(max_length=5, blank=True, null=True)
    GPA = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)
    graded_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'GRADES'

    def __str__(self):
        return f"Grade for {self.enrollment}"
