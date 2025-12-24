from django.urls import path
from . import views

urlpatterns = [
    # 🔐 AUTH
    path('', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('home/', views.home_view, name='home'),
    path('logout/', views.logout_view, name='logout'),

    # 🏢 DEPARTMENT
    path('departments/', views.department_list, name='departments'),
    path('department/add/', views.add_department, name='add_department'),
    path('departments/<int:id>/', views.department_detail, name='department_detail'),

    # 👨‍💼 EMPLOYEE
    path('employee/', views.employee_list, name='employee_list'),
    path('employee/add/', views.add_employee, name='add_employee'),
]
