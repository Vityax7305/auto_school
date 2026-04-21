from .models import BasicInformation

def site_info(request):
    info = BasicInformation.objects.first()
    return {'site_info': info}