from django.urls import path
from . import views

urlpatterns = [

    path("", views.login_view, name="login"),

    path("dashboard/", views.dashboard, name="dashboard"),

    path("employees/", views.employee_list, name="employee_list"),

    path("add/", views.add_employee, name="add_employee"),

    path("edit/<int:pk>/", views.edit_employee, name="edit_employee"),

    path("delete/<int:pk>/", views.delete_employee, name="delete_employee"),

    path("logout/", views.logout_view, name="logout"),
]