from django.urls import path
from. import views

urlpatterns = [    
   path('',views.Todolist, name="Todolist"),
   path('create/',views.TodoCreate, name="TodoCreate"),
   path('detail/<uuid:pk>/', views.TodoDetail, name='TodoDetail'),
   path('update/<uuid:pk>/', views.Todoupdate, name='Todoupdate'),
   path('delete/<uuid:pk>/', views.Tododelete, name='Tododelete')
]
