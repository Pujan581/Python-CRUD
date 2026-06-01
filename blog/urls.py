from django.urls import path
from .views import *

urlpatterns = [
    path("", home, name="home"),
    path("detail/<int:id>/", detail_blog, name="detail_blog"),
    path("update/<int:id>/", update_blog, name="update_blog"),
    path("delete/<int:id>/", delete_blog, name="delete_blog"),
]
