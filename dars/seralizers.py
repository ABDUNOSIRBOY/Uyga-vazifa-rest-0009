from rest_framework.serializers import ModelSerializer
from .models import Telefon
from .models import Noutbook
from .models import Televizor
from .models import Student



class TelefonSeralizer(ModelSerializer):

    class Meta:
        model = Telefon
        fields = "__all__"

class NoutbookSeralizer(ModelSerializer):

    class Meta:
        model = Noutbook
        fields = "__all__"

class TelevizorSeralizer(ModelSerializer):

    class Meta:
        model = Televizor
        fields = "__all__"

class StudentSeralizer(ModelSerializer):

    class Meta:
        model = Student
        fields = "__all__"