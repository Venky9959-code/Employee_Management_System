from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee
from .forms import EmployeeForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):

    total = Employee.objects.count()

    departments = Employee.objects.values("department").distinct().count()

    total_salary = sum(emp.salary for emp in Employee.objects.all())

    context = {

        "total": total,

        "departments": departments,

        "total_salary": total_salary,

    }

    return render(request,
                  "dashboard.html",
                  context)

@login_required
def employee_list(request):

    search = request.GET.get("search")

    employees = Employee.objects.all()

    if search:
        employees = employees.filter(name__icontains=search)

    return render(request,
                  "employee_list.html",
                  {
                      "employees": employees
                  })

@login_required
def add_employee(request):

    if request.method == "POST":

        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("employee_list")

    else:
        form = EmployeeForm()

    return render(request, "employee_form.html", {
        "form": form
    })


@login_required
def edit_employee(request, pk):

    employee = get_object_or_404(Employee, pk=pk)

    if request.method == "POST":

        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            form.save()
            return redirect("employee_list")

    else:
        form = EmployeeForm(instance=employee)

    return render(request, "employee_form.html", {
        "form": form
    })

@login_required
def delete_employee(request, pk):

    employee = get_object_or_404(Employee, pk=pk)

    employee.delete()

    return redirect("employee_list")

def login_view(request):

    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request,
                            username=username,
                            password=password)

        if user is not None:
            login(request, user)
            return redirect("dashboard")

        messages.error(request, "Invalid Username or Password")

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("login")