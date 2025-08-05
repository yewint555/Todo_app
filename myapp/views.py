from django.shortcuts import render,redirect,get_object_or_404
from .models import Todomodel

# Create your views here.


#list function
def Todolist(request):
    todo = Todomodel.objects.all()
    contex = {
        'todo' : todo
    }
    return render(request,'index.html',contex)

#create function
def TodoCreate(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get(' description')
        completed = request.POST.get('completed') == 'on'

        Todomodel.objects.create(
            title=title,
            description=description,
            completed=completed,
        )

        return redirect('Todolist')
    return render(request, 'todo_form.html')

#detail function
def TodoDetail(request,pk):
    todo = get_object_or_404(Todomodel,pk=pk)
    return render(request, 'todo_detail.html', {'todo':todo})
       
#update function
def Todoupdate(request,pk):
    todo = get_object_or_404(Todomodel,pk=pk)

    if request.method == 'POST':
        todo.title = request.POST.get('title')
        todo.description = request.POST.get('description')
        todo.completed = request.POST.get('completed') =='on'
        todo.save()
        return redirect('Todolist')
    return render(request, 'todo_form.html', {'todo':todo})

#delete function
def Tododelete(request,pk):
    todo = get_object_or_404(Todomodel, pk=pk)

    if request.method == 'POST':
        todo.delete()
        return redirect('Todolist')
    return render(request, 'index.html', {'todo':todo})



