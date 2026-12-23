from drf_spectacular.utils import extend_schema
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.accounts.serializers import CreateUserSerializer

from .serializers import CreateUserSerializer


class RegisterAPIView(APIView):
    serializers_class = CreateUserSerializer

    @extend_schema(request=CreateUserSerializer)
    def post(self, request):
        serializer = self.serializers_class(data=request.data)
        if serializer.is_valid():
            serializer.save()

            return Response({"message": "success"}, status=201)

        return Response(serializer.errors, status=400)
