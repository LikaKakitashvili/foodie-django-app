from django.urls import path
from . import views
app_name="sandbox"
urlpatterns =[
    path("feedback/", views.feedback_view, name="feedback"),
    path("feedback_review/", views.feedback_review, name="feedback_review")
]
