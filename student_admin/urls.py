
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # API endpoints for Student CRUD operations
    path('students/', views.list_students, name='list_students'),
    path('students/create/', views.create_student, name='create_student'),
    path('students/<int:student_id>/', views.get_student, name='get_student'),
    path('students/<int:student_id>/update/', views.update_student, name='update_student'),
    path('students/<int:student_id>/delete/', views.delete_student, name='delete_student'),

]