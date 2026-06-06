
from django.urls import path
from hospital.views import About, Home, Contact, Login, Index,View_Doctor, Delete_Doctor, Add_Doctor, View_Patient, Delete_Patient, Add_Patient, Add_Appoinment, View_Appoinment, Delete_Appoinment

urlpatterns = [
    path('', Home, name="home"),
    path('about/', About, name="about"),
    path('contact/', Contact, name="contact"),
    path('admin_login/', Login, name="admin_login"),
    path('index/', Index, name="dashboard"),
    path('view_doctor/', View_Doctor, name="view_doctor"),
    path('delete_doctor(?p<int:pid>)/', Delete_Doctor, name="delete_doctor"),
    path('add_doctor/', Add_Doctor, name="add_doctor"),
    path('view_patient/', View_Patient, name="view_patient"),  
    path('delete_patient(?p<int:pid>)/', Delete_Patient, name="delete_patient"),  
    path('add_patient/', Add_Patient, name="add_patient"),
    path('view_appoinment/', View_Appoinment, name="view_appoinment"),
    path('delete_appoinment(?p<int:pid>)/', Delete_Appoinment, name="delete_appoinment"),
    path('add_appoinment/', Add_Appoinment, name="add_appoinment"),
   
    
]