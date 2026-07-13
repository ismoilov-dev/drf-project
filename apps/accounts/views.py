from django.shortcuts import render
from rest_framework.views import APIView
from .serializers import RegisterSerializers, LoginSerilaizers
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from apps.accounts.tasks import send_otp_email

send_otp_email.delay(user.email, otp_code)

class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializers = RegisterSerializers(data=request.data)
        serializers.is_valid(raise_exception=True)
        serializers.save()
        return Response({
            'message': 'Emailga otp code ketdi'
        }, status=200)

class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializers = LoginSerilaizers(data=request.data)
        if serializers.is_valid():
            user = serializers.save()
            refresh = RefreshToken.for_user(user)
            return Response({
                'message': 'Login Success',
                'access': str(refresh.access_token),
                'refresh': str(refresh)
            })
        return Response(serializers.errors)