from django.urls import path,include
from .import views
urlpatterns = [

path('form', views.forms, name='form'),
path('table', views.table, name='table'),
path('update_forms/<int:id>/', views.update_forms, name='update_forms'),
path('student_delete/<int:id>/',views.student_delete,name='student_delete'),
]

