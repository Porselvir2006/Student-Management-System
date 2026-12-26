from django.shortcuts import render
from django.http import HttpResponse
from .models import Department,Placementcell
from .forms import SearchForm
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import DepartmentSerializer
from rest_framework import status

# Create your views here.
def index(request):
    return render(request,"index.html")
def home(request):
    x = {
        'Name' : 'Porselvi',
        'Age' : 20,
        'Place': 'Chennai'
    }
    return render(request,"home.html",x)
def about(request):
    return render(request,"about.html")
def department(request):
    dict_dept={
        'dept' : Department.objects.all()
    }
    return render(request,"department.html",dict_dept)
@api_view(['GET', 'POST'])
def department_api(request):

    if request.method == 'GET':
        departments = Department.objects.all()

        serializer = DepartmentSerializer(
            departments,
            many=True
        )

        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = DepartmentSerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def department_detail_api(request, pk):
    try:
        department = Department.objects.get(pk=pk)
    except Department.DoesNotExist:
        return Response(
            {"error": "Department not found"},
            status=404
        )

    if request.method == 'GET':
        serializer = DepartmentSerializer(department)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = DepartmentSerializer(
            department,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    elif request.method == 'PATCH':
        serializer = DepartmentSerializer(
            department,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    elif request.method == 'DELETE':
        department.delete()
        return Response(status=204)

def placementcell(request):
    dict_place = {
        'placementcell' : Placementcell.objects.all()
    }
    return render(request,"placementcell.html",dict_place)
def search(request):
    if request.method == "POST":
        form = SearchForm(request.POST)
        if form.is_valid():
            form.save()
    form = SearchForm
    dict_form = {
        'form':form
    }
    return render(request,"search.html",dict_form)
def contact(request):
    return render(request,"contact.html")
