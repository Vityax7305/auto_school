from django.urls import path
from .views import HomePageView, SectionView

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),
    path('sveden/<slug:section>/', SectionView.as_view(), name='section'),
]