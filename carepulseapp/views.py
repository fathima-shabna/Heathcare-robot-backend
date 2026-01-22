from django.shortcuts import HttpResponse, render
from django.views import View
from .models import *
from carepulseapp.forms import *

# Create your views here.
class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')
    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            obj = LoginTable.objects.get(username=username, password=password)
            request.session['user_id'] = obj.id
            print(request.session['user_id'])
            if obj.usertype == 'admin':
                return HttpResponse('''<script>alert("Login successful");window.location='home'</script>''')
            else:
                return HttpResponse('''<script>alert("Login unsuccessful");window.location='/'</script>''')
        except LoginTable.DoesNotExist:
            return HttpResponse('''<script>alert("Invalid credentials");window.location='/'</script>''')

    
class AddPatient(View):
    def get(self, request):
        return render(request, 'addpatient.html')
    def post(self, request):
        u=UserForm(request.POST)
        if u.is_valid():
            u.save()
            return HttpResponse(
            '''<script>alert("Patient added successfully");window.location='viewpatient'</script>'''
        )
        

class ViewPatient(View):
    def get(self, request):
        u=UserTable.objects.all()
        return render(request, 'viewpatient.html', {'patients': u})
    
class EditPatient(View):
    def get(self, request):
        return render(request, 'editpatient.html')

class AddMedicine(View):
    def get(self, request):
        return render(request, 'addmedicine.html')

class ViewMedicine(View):
    def get(self, request):
        return render(request, 'viewmedicine.html')
    
class EditMedicine(View):
    def get(self, request):
        return render(request, 'editmedicine.html')

class Alert(View):
    def get(self, request):
        return render(request, 'alert.html')

class FileUpload(View):
    def get(self, request):
        return render(request, 'fileupload.html')
    
class AdminHome(View):
    def get(self, request):
        return render(request, 'home.html')

