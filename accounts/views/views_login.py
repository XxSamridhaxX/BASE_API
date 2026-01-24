from config.globalimports import *
from config.globalparams import *
from django.shortcuts import render
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
import base64
from ..models import User
from django.utils import timezone as tz

class LoginApiView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]
    def post(self, request):

        auth = request.META['HTTP_AUTHORIZATION']
        encoded_data = auth.split()[1]
        decoded_data = base64.b64decode(encoded_data).decode('utf-8').split(':')
        username = decoded_data[0]
        password = decoded_data[1]


        user = authenticate(username = username, password = password)
        
        if user:
            token,created = Token.objects.get_or_create(user = user)
            if not created or (tz.now() - token.created).total_seconds() > TOKEN_EXPIRY_TIME:
                    token.delete()
                    token = Token.objects.create(user = user)
                
            result_message = {
                "username":user.username,
                "Token":token.key
            }
            return Response(result_message,status= status.HTTP_200_OK)
        else:
            result_message = {
                "error_message":"Invalid Credentials"
            }
            return Response(result_message, status= status.HTTP_401_UNAUTHORIZED )



