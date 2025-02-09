# render views here
from django.shortcuts import render

# render home view
def home(request):
    return render(request,'index.html')