from django.shortcuts import render
from file_manager.models import UploadedFile

def home(request):
    files = UploadedFile.objects.all().order_by('-uploaded_at')[:10]
    return render(request, 'main/home.html', {'files': files})