from django.urls import path
from .views import NewModelViewset

urlpatterns = [
    path('new_app1/',NewModelViewset.as_view({'get': 'list', 'post': 'create'}))
]