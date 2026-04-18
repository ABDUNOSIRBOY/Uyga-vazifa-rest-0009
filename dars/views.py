from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .seralizers import TelefonSeralizer
from .seralizers import NoutbookSeralizer
from .seralizers import TelevizorSeralizer
from .seralizers import StudentSeralizer
from .models import Telefon
from .models import Noutbook
from .models import Televizor
from .models import Student




class TelefonListCreateApiView(ListCreateAPIView):
    queryset = Telefon.objects.all()
    serializer_class = TelefonSeralizer

class TelefonDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Telefon.objects.all()
    serializer_class = TelefonSeralizer


class NoutbookSeralizerApiView(ListCreateAPIView):
    queryset = Noutbook.objects.all()
    serializer_class = NoutbookSeralizer

class NoutbookDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Noutbook.objects.all()
    serializer_class = NoutbookSeralizer


class TelevizorSeralizerApiView(ListCreateAPIView):
    queryset = Televizor.objects.all()
    serializer_class = TelevizorSeralizer

class TelevizorDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Televizor.objects.all()
    serializer_class = TelevizorSeralizer




class StudentSeralizerApiView(ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSeralizer

class StudentDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSeralizer