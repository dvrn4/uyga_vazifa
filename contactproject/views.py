from  .serializers import ContactSerializer
from .models import contact
from rest_framework.generics import ListAPIView,CreateAPIView,UpdateAPIView,DestroyAPIView,RetrieveUpdateDestroyAPIView
# Create your views here.



class ContactlistAPIView(ListAPIView):
    queryset = contact.objects.all()
    serializer_class = ContactSerializer

class ContactCreateAPIView(CreateAPIView):
    queryset = contact.objects.all()
    serializer_class = ContactSerializer

class ContactUpdateAPIView(UpdateAPIView):
    queryset = contact.objects.all()
    serializer_class = ContactSerializer

class ContactDeleteAPIView(DestroyAPIView):
    queryset = contact.objects.all()
    serializer_class = ContactSerializer

class ContactMixedAPIView(RetrieveUpdateDestroyAPIView):
    queryset = contact.objects.all()
    serializer_class = ContactSerializer
