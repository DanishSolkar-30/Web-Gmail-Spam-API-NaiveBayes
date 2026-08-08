from django.urls import path
from . import views


urlpatterns = [

    # Dashboard
    path(
        "",
        views.dashboard,
        name="dashboard"
    ),

    # Manual Email Check
    path(
        "manual/",
        views.manual_check,
        name="manual_check"
    ),

    # Manual Prediction API
    path(
        "predict/",
        views.predict_email,
        name="predict_email"
    ),

    # Gmail Inbox
    path(
        "gmail/",
        views.gmail_emails,
        name="gmail_emails"
    ),

    # Gmail Authentication
    path(
        "gmail/authenticate/",
        views.gmail_authenticate,
        name="gmail_authenticate"
    ),

]