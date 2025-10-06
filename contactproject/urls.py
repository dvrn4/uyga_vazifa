from django.urls import path
from. views import ContactlistAPIView,ContactCreateAPIView,ContactUpdateAPIView,ContactDeleteAPIView,ContactMixedAPIView

urlpatterns=[
    path('contact/',ContactlistAPIView.as_view(),name='contact_list'),
    path('create/contact/',ContactCreateAPIView.as_view(),name='create_contact'),
    path('update/contact/<int:pk>/',ContactUpdateAPIView.as_view(),name='update_contact'),
    path('delete/contact/<int:pk>/',ContactDeleteAPIView.as_view(),name="delete_contact"),
    path('mixed/contact/<int:pk>/',ContactMixedAPIView.as_view(),name='Mixed_contact')
]
