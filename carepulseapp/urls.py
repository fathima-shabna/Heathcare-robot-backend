
# from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('', LoginView.as_view(), name='login'),
    # path('home', )
    path('addpatient', AddPatient.as_view(), name='addpatient'),
    path('viewpatient',ViewPatient.as_view(), name='viewpatient'),
    path('editpatient', EditPatient.as_view(), name='editpatient'),
    path('addmedicine', AddMedicine.as_view(), name='addmedicine'),
    path('viewmedicine', ViewMedicine.as_view(), name='viewmedicine'),
    path('editmedicine', EditMedicine.as_view(), name='editmedicine'),
    path('fileupload', FileUpload.as_view(), name='fileupload'),
    path('alert', Alert.as_view(), name='alert'),
    path('home', AdminHome.as_view(), name='homed')
]
