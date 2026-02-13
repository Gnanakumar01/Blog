
# Employee
from django.shortcuts import render
from .models import Employee
from django.db.models import Q

from django.shortcuts import render


def employee_home(request):
    """
    Display employee home page.
    """
    return render(request, "empapp/employee_home.html")


def employee_search(request, field, lookup):
    query = request.GET.get("q")   # value from search box
    employees = Employee.objects.none()

    if query:
        if field == "empname":
            if lookup == "startswith":
                employees = Employee.objects.filter(fname__startswith=query)
            elif lookup == "contains":
                employees = Employee.objects.filter(fname__icontains=query)

        elif field == "empage":
            if lookup == "lte":
                employees = Employee.objects.filter(age__lte=query)

    return render(request, "empapp/employee_search.html", {"employees": employees, "query": query})



