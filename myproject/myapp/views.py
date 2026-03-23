from django.shortcuts import get_object_or_404, redirect, render
from myapp.models import college

# Create your views here.



def forms(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')

        college.objects.create(
            name=name,
            email=email,
            age=age
        )
        students=college.objects.all()
       

   
    return render(request, 'forms.html', {'students': college})
def table(request):
    students=college.objects.all()
    return render(request, 'table.html', {'students': students})

def update_forms(request,id):
    students=get_objecdt_or_404(college,id=id)
    if request.method == "POST":
        
        students.name = request.POST.get('name')
        students.email = request.POST.get('email')
        students.age = request.POST.get('age')
        students.save()
        return redirect('table')
    
    return render(request, 'update_forms.html', {'students': students})
def student_delete(request, id):
        student = get_object_or_404(college, id=id)
        student.delete()
        return redirect('table')