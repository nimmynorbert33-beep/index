from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm
#def home(request):
#   return render(request, &#39;home.html&#39;)
def student_list(request):
    students = Student.objects.all()
    return render(request, 'list.html', {'students': students})
def student_create(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save() 
        return redirect('student_list')

    return render(request, 'form.html', {'form': form})
def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request, 'form.html', {'form': form})
def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')
    