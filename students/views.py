from django.shortcuts import render

# Create your views here.
from .models import Student

def student_list(request):
    students = Student.objects.all()
    print(type(students))
    return render(request, 'students/list.html', {'students': students})