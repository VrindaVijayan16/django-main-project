from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Department, Employee


# 🔐 LOGIN VIEW
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password ❌")

    return render(request, 'accounts/login.html')


# 📝 REGISTER VIEW
def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm  = request.POST.get('confirm')

        if password != confirm:
            messages.error(request, "Password not matched ❌")

        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists ❌")

        else:
            User.objects.create_user(username=username, password=password)
            messages.success(request, "Registration successful ✅")
            return redirect('login')

    return render(request, 'accounts/register.html')


# 🏠 HOME VIEW
@login_required
def home_view(request):
    departments = Department.objects.all()
    return render(request, 'accounts/home.html', {
        'departments': departments
    })


# 🚪 LOGOUT
@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


# 📋 DEPARTMENT LIST
@login_required
def department_list(request):
    departments = Department.objects.all()
    return render(request, 'accounts/departments.html', {
        'departments': departments
    })


# 📄 DEPARTMENT DETAIL
@login_required
def department_detail(request, id):
    department = get_object_or_404(Department, id=id)
    employees = department.employees.all()

    return render(request, 'accounts/departments_detail.html', {
        'department': department,
        'employees': employees
    })


# ➕ ADD EMPLOYEE (FINAL)
@login_required
def add_employee(request):
    departments = Department.objects.all()

    if request.method == "POST":
        Employee.objects.create(
            empid=request.POST.get("empid"),
            name=request.POST.get("name"),
            salary=request.POST.get("salary"),
            department_id=request.POST.get("department"),
            photo=request.FILES.get("photo")
        )
        return redirect("employee_list")   # ✅ make sure this URL exists

    return render(request, "accounts/add_employee.html", {
        "departments": departments
    })


# 👥 EMPLOYEE LIST
@login_required
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, "accounts/employee_list.html", {
        "employees": employees
    })
def add_department(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        if name:
            Department.objects.create(name=name)
            return redirect('departments')

    return render(request, 'accounts/add_department.html')